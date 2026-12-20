"""Variantes articuladas independentes. Execute pelo Blender 4.5."""
import json
import math
import runpy
import struct
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import lib as L

OUT = SRC.parent / 'animated'
PILOTOS = {
    'mamiferos/onca_pintada': 'Caminhar',
    'mamiferos/mico_leao_dourado': 'Caminhar',
    'aves/arara_azul_de_lear': 'Alongar',
    'aves/ararinha_azul': 'Alongar',
    'peixes/mero': 'Nadar',
    'repteis/tartaruga_cabecuda': 'Nadar',
}


def perched(objects):
    """Mantém a cabeça rígida, com origem na junção do pescoço."""
    def vertices(ob):
        return [ob.matrix_world @ v.co for v in ob.data.vertices]

    def center(ob):
        pts = vertices(ob)
        return sum(pts, Vector()) / len(pts)

    head = next(o for o in objects if o.name.split('.')[0] == 'cabeca')
    skull = center(head)
    radius = max((v-skull).length for v in vertices(head))
    neck = next((center(o) for o in objects if o.name == 'pescoco'), None)
    joint = skull.lerp(neck, .46) if neck is not None else skull + Vector((0, .15*radius, -.32*radius))
    group = []
    for i, obj in enumerate(objects):
        name = obj.name.split('.')[0]
        point = center(obj)
        local = point-skull
        if name in {'cabeca', 'bico', 'olho', 'capuz', 'crista', 'bone', 'mandibula', 'barbela'}:
            group.append(i)
        elif name in {'cano', 'tubo', 'prisma', 'esfera', 'lamina', 'mancha'}:
            if local.length < radius*1.13 or local.y < -.55*radius:
                group.append(i)
    return {'cabeca': (group, joint)}


def butterfly(objects):
    # O molde monta as duas placas e todas as camadas de cor antes do tórax.
    from _moldes.invertebrados import Z_CORPO
    groups = {f'asa{s}': ([], (s*.05, 0, Z_CORPO+.02)) for s in (1, -1)}
    for i, obj in enumerate(objects):
        name = obj.name.split('.')[0]
        if name == 'tubo':
            break
        assert name in ('asa', 'cauda', 'face'), name
        side = 1 if sum((obj.matrix_world @ v.co).x for v in obj.data.vertices) > 0 else -1
        groups[f'asa{side}'][0].append(i)
    assert all(ids for ids, _ in groups.values())
    return groups


def quadruped(objects):
    # pernas() cria coxa, canela e pé em sequência. O primeiro anel define o pivô.
    groups = {}
    for i, obj in enumerate(objects):
        if obj.name.split('.')[0] != 'caixa':
            continue
        thigh, shin = objects[i-2:i]
        assert all(o.name.startswith('tubo') for o in (thigh, shin))
        vertices = thigh.data.vertices
        n = len(vertices)//2
        pivot = sum((thigh.matrix_world @ v.co for v in vertices[:n]), Vector()) / n
        side = 1 if pivot.x > 0 else -1
        part = 'frente' if pivot.y < 0 else 'tras'
        groups[f'{part}{side}'] = ([i-2, i-1, i], pivot)
    assert len(groups) == 4
    return groups


def rig(key, objects):
    if key == 'invertebrados/urucu_nordestina':
        wings = [i for i, o in enumerate(objects) if o.name.startswith('lamina')]
        assert len(wings) == 2
        return {f'dobrada{s}': ([i], (s*.03, -.2, .555)) for s, i in zip((1, -1), wings)}
    if key.startswith('invertebrados/libelula_'):
        groups = {}
        for i, obj in enumerate(objects):
            if obj.name.startswith('asa'):
                s = 1 if (obj.matrix_world @ obj.data.vertices[0].co).x > 0 else -1
                front = len(groups) < 2
                part = ('anterior' if front else 'posterior') + str(s)
                groups[part] = ([i], (s*.05, -.33 if front else -.2, .19))
            elif obj.name.startswith('face'):
                groups[part][0].append(i)
        assert len(groups) == 4
        return groups
    if key.startswith('invertebrados/'):
        return butterfly(objects)
    if key.startswith('mamiferos/') and key not in PILOTOS:
        return quadruped(objects)
    # Peças na ordem do construir(). As coordenadas são as do molde, antes da normalização.
    if key.startswith('aves/') and key not in PILOTOS:
        return perched(objects)
    if key.startswith('aves/'):
        center = sum((objects[2].matrix_world @ v.co for v in objects[2].data.vertices), Vector()) / len(objects[2].data.vertices)
        y, z = center.y, center.z
        groups = {'cabeca': ([], (0, y * .74, z * .88)), 'cauda': ([], (0, -y, z * .2))}
        for i, obj in enumerate(objects):
            name = obj.name.split('.')[0]
            if name in ('cabeca', 'bico', 'mandibula', 'olho', 'mancha'):
                groups['cabeca'][0].append(i)
            elif name.startswith('cauda'):
                groups['cauda'][0].append(i)
            elif name.startswith('asa'):
                side = 1 if (obj.matrix_world @ obj.data.vertices[0].co).x > 0 else -1
                groups.setdefault(f'asa{side}', ([], (side*z*.22, 0, z*.74)))[0].append(i)
        assert len(groups) == 4 and all(g[0] for g in groups.values())
        return groups
    if key.startswith('repteis/'):
        return {'cabeca': (range(8, 16), (0, -.47, .2)),
                'asa1': ([3, 31], (.319, -.24, .18)), 'asa-1': ([5, 32], (-.319, -.24, .18)),
                'leme1': ([4], (.21, .36, .17)), 'leme-1': ([6], (-.21, .36, .17))}
    if key.startswith('peixes/'):
        return {'cauda': ([5], (0, .72, .5)), 'leme1': ([8], (.29, -.4, .45)),
                'leme-1': ([9], (-.29, -.4, .45))}
    jaguar = key.endswith('onca_pintada')
    groups = ({'cabeca': (range(10, 17), (0, -.6, .71)), 'cauda': ([17, 18], (0, .6, .6))}
              if jaguar else {'cabeca': ([9, 10, 11, 12, 14, 15], (0, -.135, .19)),
                              'cauda': ([13], (0, .12, .15))})
    for base, side in [(2, 1), (6, -1)]:
        if jaguar:
            groups[f'frente{side}'] = ([base, base+2], (side*.11, -.42, .6))
            groups[f'tras{side}'] = ([base+1, base+3], (side*.11, .4, .62))
        else:
            groups[f'frente{side}'] = ([base-1, base], (side*.046, -.1, .15))
            groups[f'tras{side}'] = ([base+1, base+2], (side*.046, .1, .15))
    return groups


def assemble(key):
    objects = list(L._objetos)
    groups = rig(key, objects)
    used = [i for ids, _ in groups.values() for i in ids]
    assert len(used) == len(set(used))
    groups['corpo'] = ([i for i in range(len(objects)) if i not in used], (0, 0, 0))
    points = [o.matrix_world @ v.co for o in objects for v in o.data.vertices]
    low = Vector(map(min, zip(*points)))
    high = Vector(map(max, zip(*points)))
    offset = (low + high) / 2
    offset.z = low.z
    norm = Matrix.Scale(1 / max(high - low), 4) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation(-offset)
    legs = {}
    for name, (ids, pivot) in groups.items():
        parts = [objects[i] for i in ids]
        origin = norm @ Vector(pivot)
        for obj in parts:
            obj.data.transform(Matrix.Translation(-origin) @ norm @ obj.matrix_world)
            obj.matrix_world = Matrix.Identity(4)
        root = parts[0]
        if len(parts) > 1:
            with bpy.context.temp_override(active_object=root, selected_editable_objects=parts, selected_objects=parts):
                bpy.ops.object.join()
        if name.startswith(('frente', 'tras')):
            legs[name] = [(v.co.z, -v.co.y) for v in root.data.vertices]  # glTF Y, Z
        root.location = origin
        root.name = 'rig_' + name
    bpy.context.view_layer.update()
    return legs


def motion(part, clip, t):
    active = clip != 'Repouso'
    side = -1 if '-' in part else 1
    wave = math.sin(t)
    if part.startswith('dobrada'):
        return 1, -side * (12 if active else 2) * (1 - math.cos(t))
    if part.startswith(('anterior', 'posterior')):
        phase = t if part.startswith('anterior') else t - math.pi/3
        return 2, -side * (11 if active else 1.5) * (1 - math.cos(phase))
    if part.startswith(('frente', 'tras')):
        return 0, side * (1 if part.startswith('frente') else -1) * 13 * wave if active else 0
    if part == 'cabeca' and clip == 'Observar':
        # Acelera e desacelera o giro, com uma pausa em cada direção.
        return 1, 16 * math.tanh(2*wave)
    if part == 'cabeca':
        return 1, (5 if active else 9) * wave
    if part == 'cauda':
        return 1, (22 if clip == 'Nadar' else 11 if active else 4) * wave
    if part.startswith('asa'):
        if clip == 'Bater asas':
            # A normalização inverte X. Eleve ambas as asas sem atravessar o apoio.
            return 2, -side * 24 * (1 - math.cos(t))
        angle = 29 * wave if clip == 'Nadar' else (12 if active else 1.5) * (1 - math.cos(t))
        return 2, side * angle
    return 1, side * (14 if active else 4) * wave


def add_clips(path, action, legs):
    # glTF usa Y vertical. Cada canal gira em torno da origem local já exportada.
    raw = path.read_bytes()
    n = struct.unpack_from('<I', raw, 12)[0]
    doc = json.loads(raw[20:20+n])
    buf = bytearray(raw[28+n:])
    doc['animations'] = []

    def floats(values, kind):
        offset = len(buf)
        size = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[kind]
        buf.extend(struct.pack(f'<{len(values)}f', *values))
        views = doc['bufferViews']
        views.append(dict(buffer=0, byteOffset=offset, byteLength=len(buf)-offset))
        acc = dict(bufferView=len(views)-1, componentType=5126, count=len(values)//size, type=kind)
        if size == 1:
            acc.update(min=[0], max=[values[-1]])
        doc['accessors'].append(acc)
        return len(doc['accessors'])-1

    for clip, seconds in [('Repouso', 4), (action, {'Caminhar': 1.1, 'Alongar': 2.8, 'Nadar': 1.6, 'Observar': 3.1, 'Bater asas': .84}[action])]:
        channels, samplers = [], []
        times = floats([i*seconds/32 for i in range(33)], 'SCALAR')
        for index, node in enumerate(doc['nodes']):
            part = node['name'].removeprefix('rig_')
            if part == 'corpo':
                if legs and clip == 'Repouso':
                    # Expansão lateral discreta, sem deslocar os pés nem a base.
                    breath = [component for i in range(33)
                              for component in (1 + .024 * math.sin(math.tau*(i % 32)/32), 1, 1)]
                    channels.append(dict(sampler=len(samplers), target=dict(node=index, path='scale')))
                    samplers.append(dict(input=times, output=floats(breath, 'VEC3'), interpolation='LINEAR'))
                continue
            rotations, positions = [], []
            for frame in range(33):
                axis, degrees = motion(part, clip, math.tau*(frame % 32)/32)
                half = math.radians(degrees)/2
                q = [0., 0., 0., math.cos(half)]
                q[axis] = math.sin(half)
                rotations.extend(q)
                if part in legs and clip == 'Caminhar':
                    # Compensa a altura do ponto mais baixo do pé durante o apoio.
                    x, y, z = node['translation']
                    floor = min(h*math.cos(2*half) - d*math.sin(2*half) for h, d in legs[part])
                    phase = math.tau*(frame % 32)/32
                    sign = (-1 if '-' in part else 1) * (1 if part.startswith('frente') else -1)
                    lift = .11*y*max(0, sign*math.cos(phase))**2
                    positions.extend((x, -floor + lift, z))
            channels.append(dict(sampler=len(samplers), target=dict(node=index, path='rotation')))
            samplers.append(dict(input=times, output=floats(rotations, 'VEC4'), interpolation='LINEAR'))
            if positions:
                channels.append(dict(sampler=len(samplers), target=dict(node=index, path='translation')))
                samplers.append(dict(input=times, output=floats(positions, 'VEC3'), interpolation='LINEAR'))
        doc['animations'].append(dict(name=clip, channels=channels, samplers=samplers))
    doc['buffers'][0]['byteLength'] = len(buf)
    data = json.dumps(doc, separators=(',', ':')).encode()
    data += b' ' * (-len(data) % 4)
    path.write_bytes(struct.pack('<4sIIII', b'glTF', 2, 28+len(data)+len(buf), len(data), 0x4e4f534a)
                     + data + struct.pack('<I4s', len(buf), b'BIN\0') + buf)


if __name__ == '__main__':
    sys.path.insert(0, str(SRC.parent / 'tools'))
    from gerar_nado import expand, profile
    catalog = json.loads((SRC.parent / 'models/catalogo.json').read_text(encoding='utf8'))
    index = dict(PILOTOS)
    index.update({k: 'Observar' for k, item in catalog.items()
                  if k.startswith('aves/') and k not in PILOTOS and profile(item)[0] == 'ave'})
    for key, item in catalog.items():
        style, action = profile(item)
        if style in ('asas_rigidas', 'quadrupede'):
            index[key] = action
    for key, action in index.items():
        L.limpar()
        runpy.run_path(str(SRC / (key + '.py')))['construir']()
        legs = assemble(key)
        path = OUT / (key + '.glb')
        path.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.export_scene.gltf(filepath=str(path), export_format='GLB', export_animations=False,
                                  export_texcoords=False, export_yup=True, export_apply=True)
        L._neutralizar_glb(str(path))
        add_clips(path, action, legs)
    expand(index)
