"""
Kit Fauna Ameaçada Low Poly - biblioteca dos geradores de modelos no Blender (bpy). Domínio público (CC0 1.0).
Veio da lib do Kit Props Brasil Low Poly (mesmas peças básicas e paleta), com peças orgânicas (tubo, lâmina)
e a normalização de escala dos animais.

Cada src/<grupo>/<id>.py monta UM animal e exporta models/<grupo>/<id>.glb:

    blender -b --factory-startup --python src/<grupo>/<id>.py
    blender -b --factory-startup --python src/gerar_todos.py          # todos (ou só: -- aves peixes)

Cada script declara no topo os metadados da espécie (lidos por gerar_todos.py para o catálogo):

    ESPECIE = 'Panthera onca'          # nome científico como no Livro Vermelho 2018
    NOME = 'Onça-pintada'              # nome comum em português
    CATEGORIA = 'VU'                   # CR, EN ou VU (Livro Vermelho da Fauna Brasileira Ameaçada, ICMBio 2018)
    TAMANHO_REAL = 2.4                 # maior dimensão do animal real, em metros (corpo + cauda, envergadura...)

Convenções:
- Monte em qualquer unidade: na exportação o animal é NORMALIZADO para a maior dimensão = 1,0 unidade,
  centrado em x/y e apoiado em z = 0. Para a escala real, multiplique por TAMANHO_REAL (vai no catálogo).
- FRENTE (cabeça) para -Y do Blender e o lado direito (+X) também caprichado. `exportar` gira 180° em Z,
  então no glTF (Y para cima) a cabeça fica para -Z, como na maioria das engines.
- Só cores chapadas: cada material é um Principled BSDF com cor base da PALETA (sem textura, sem UV).
  Cores próprias de um grupo entram com L.PALETA.update({...}) no src/_moldes/<grupo>.py, nunca em hex solto.
- Sombreamento facetado (flat), sem chanfro.
- Orçamento: até 800 triângulos e 150 KB por animal (a maioria fica entre 250 e 600).
"""
import json
import math
import os
import struct
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

ALVO = 1.0   # maior dimensão depois da normalização

# Paleta em sRGB (#rrggbb). As 1ªs entradas vêm dos kits irmãos; depois, cores de pelagem, plumagem e escamas.
PALETA = {
    'parede': '#f4f1ea',
    'creme': '#f2e2b6',
    'concreto': '#cfccc4',
    'concreto_escuro': '#a19e97',
    'escuro': '#3b404b',
    'metal': '#b9c3cc',
    'agua': '#3cc4dc',
    'agua_funda': '#1f8fd0',
    'grama': '#7cc85a',
    'verde': '#5cb84a',
    'verde_escuro': '#3e8a3a',
    'folha': '#8ad155',
    'madeira': '#a8743f',
    'madeira_escura': '#7a5230',
    'terra': '#8a6a4a',
    'areia': '#e3cf96',
    'pedra': '#bdb6a6',
    'amarelo': '#ffc72c',
    'laranja': '#ff9a2e',
    'vermelho': '#e04646',
    'roxo': '#7e57c2',
    'dourado': '#e9b22c',
    'flor_rosa': '#f07aa8',
    'marrom': '#8b5a2b',
    'caramelo': '#d9954a',
    'capivara': '#9a6a42',
    'terra_vermelha': '#b5552f',
    'musgo': '#6f9a3a',
    'branco': '#ffffff',
    'rosa': '#f2a7c3',
    'prata': '#c8d2db',
    'azul_arara': '#2f6fd8',
    'verde_sapo': '#62b83a',
    # Fauna: pelagem
    'preto': '#1e2024',
    'grafite': '#45484f',
    'cinza': '#8a8d93',
    'cinza_claro': '#c3c5c8',
    'cinza_azulado': '#6f7f91',
    'marrom_escuro': '#4e3423',
    'marrom_medio': '#7a5236',
    'castanho': '#9b6b43',
    'ferrugem': '#b5562a',
    'ruivo': '#c9702e',
    'fulvo': '#d9a55a',       # amarelo-pardo da onça e do veado
    'bege': '#e6d2ae',
    'palha': '#e8d9a0',
    'ouro_leao': '#f0a020',   # mico-leão-dourado
    'focinho': '#2a2522',
    'pele_rosa': '#e8a4a0',
    # Fauna: aves
    'azul': '#3f7fd6',
    'azul_escuro': '#24408f',
    'azul_cobalto': '#1f4fb5',
    'azul_celeste': '#7cc0ec',
    'turquesa': '#2fb5a8',
    'verde_papagaio': '#3fae3a',
    'verde_limao': '#9ed34a',
    'verde_oliva': '#7b8a3c',
    'amarelo_ouro': '#f6c21b',
    'amarelo_claro': '#f7e27a',
    'laranja_vivo': '#f57a1f',
    'vermelho_escuro': '#a8232a',
    'carmim': '#d0213a',
    'vinho': '#7a2440',
    'bico_claro': '#e9d9b0',
    'bico_amarelo': '#f2c53d',
    'pata': '#c49a6c',
    # Fauna: répteis, anfíbios, peixes e invertebrados
    'oliva_escuro': '#4d5a2e',
    'verde_musgo': '#5b7a3a',
    'verde_agua': '#5fb3a0',
    'creme_ventre': '#efe3c2',
    'pardo': '#9a8466',
    'laranja_sapo': '#f08a24',
    'azul_peixe': '#4a86c5',
    'prata_azulada': '#a9bccc',
    'coral': '#f07060',
    'lilas': '#b48ad6',
    'roxo_escuro': '#5e3fa0',
    'olho': '#141414',
}

_materiais = {}
_objetos = []


def _linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def material(nome):
    """Material só com cor base (Principled BSDF), um por cor da paleta."""
    if nome in _materiais:
        return _materiais[nome]
    hexa = PALETA[nome].lstrip('#')
    rgb = [_linear(int(hexa[i:i + 2], 16) / 255) for i in (0, 2, 4)]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    bsdf = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs['Base Color'].default_value = (*rgb, 1)
    bsdf.inputs['Roughness'].default_value = 0.85
    bsdf.inputs['Metallic'].default_value = 0.0
    m.diffuse_color = (*rgb, 1)
    _materiais[nome] = m
    return m


def limpar():
    """Cena vazia (chamado por gerar antes de cada modelo)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _materiais.clear()
    _objetos.clear()


def _objeto(bm, cor, nome='peca'):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = False
    ob = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material(cor))
    _objetos.append(ob)
    return ob


def _rotacao(rot):
    """rot = (rx, ry, rz) em graus → matriz 4×4."""
    rx, ry, rz = (math.radians(a) for a in rot)
    return Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X')


# --- peças básicas (as mesmas dos kits irmãos) -------------------------------------------------------------

def caixa(tam, pos, cor, rot=(0, 0, 0), nome='caixa'):
    """Caixa de tamanho (x, y, z); pos = centro em x/y e BASE em z. rot gira em torno do centro da base."""
    sx, sy, sz = tam
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    m = Matrix.Translation(pos) @ _rotacao(rot) @ Matrix.Translation((0, 0, sz / 2)) @ Matrix.Diagonal((sx, sy, sz, 1))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return _objeto(bm, cor, nome)


def cilindro(r, h, pos, cor, lados=8, r_topo=None, rot=(0, 0, 0), nome='cilindro'):
    """Cilindro (ou tronco de cone com r_topo) em pé; pos = centro da base. rot gira em torno da base."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=lados, radius1=r,
                          radius2=r if r_topo is None else r_topo, depth=h)
    m = Matrix.Translation(pos) @ _rotacao(rot) @ Matrix.Translation((0, 0, h / 2))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    if r_topo == 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    return _objeto(bm, cor, nome)


def cone(r, h, pos, cor, lados=8, rot=(0, 0, 0), nome='cone'):
    return cilindro(r, h, pos, cor, lados=lados, r_topo=0, rot=rot, nome=nome)


def cano(p1, p2, r, cor, lados=6, r2=None, nome='cano'):
    """Cilindro (ou tronco de cone, com r2) de p1 a p2: patas, bicos, chifres, antenas."""
    a, b = Vector(p1), Vector(p2)
    d = b - a
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=lados, radius1=r,
                          radius2=r if r2 is None else r2, depth=d.length)
    if r2 == 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    m = Matrix.Translation((a + b) / 2) @ rot
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return _objeto(bm, cor, nome)


def esfera(r, pos, cor, escala=(1, 1, 1), sub=1, rot=(0, 0, 0), nome='esfera'):
    """Icoesfera facetada (20 tris com sub=1); com escala vira elipsoide (cabeças, corpos, olhos). pos = centro."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    m = Matrix.Translation(pos) @ _rotacao(rot) @ Matrix.Diagonal((*escala, 1))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return _objeto(bm, cor, nome)


def cupula(r, pos, cor, lados=8, aneis=3, escala=(1, 1, 1), nome='cupula'):
    """Meia esfera facetada com a base em pos (cascos, carapaças, conchas)."""
    bm = bmesh.new()
    topo = bm.verts.new((0, 0, r))
    aneis_v = []
    for i in range(aneis):
        ang = (math.pi / 2) * (i / aneis)
        z, rr = r * math.sin(ang), r * math.cos(ang)
        aneis_v.append([bm.verts.new((rr * math.cos(2 * math.pi * k / lados), rr * math.sin(2 * math.pi * k / lados), z))
                        for k in range(lados)])
    for i in range(aneis - 1):
        for k in range(lados):
            a, b = aneis_v[i][k], aneis_v[i][(k + 1) % lados]
            c, d = aneis_v[i + 1][(k + 1) % lados], aneis_v[i + 1][k]
            bm.faces.new((a, b, c, d))
    for k in range(lados):
        bm.faces.new((aneis_v[-1][k], aneis_v[-1][(k + 1) % lados], topo))
    bm.faces.new(list(reversed(aneis_v[0])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(pos) @ Matrix.Diagonal((*escala, 1)), verts=bm.verts)
    return _objeto(bm, cor, nome)


def prisma(perfil, comprimento, pos, cor, eixo='X', rot=(0, 0, 0), nome='prisma'):
    """
    Extruda um polígono 2D. eixo 'X': perfil em (y, z) estendido ao longo de X (silhueta lateral: nadadeiras,
    caudas, cristas); 'Y': perfil em (x, z) ao longo de Y; 'Z': perfil em (x, y) subindo em Z (asas abertas
    vistas de cima, carapaças achatadas). pos = centro da extrusão.
    """
    bm = bmesh.new()
    L = comprimento
    a_, b_ = [], []
    for (u, v) in perfil:
        if eixo == 'X':
            a_.append(bm.verts.new((-L / 2, u, v)))
            b_.append(bm.verts.new((L / 2, u, v)))
        elif eixo == 'Y':
            a_.append(bm.verts.new((u, -L / 2, v)))
            b_.append(bm.verts.new((u, L / 2, v)))
        else:
            a_.append(bm.verts.new((u, v, -L / 2)))
            b_.append(bm.verts.new((u, v, L / 2)))
    n = len(perfil)
    bm.faces.new(a_)
    bm.faces.new(list(reversed(b_)))
    for i in range(n):
        bm.faces.new((a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(pos) @ _rotacao(rot), verts=bm.verts)
    return _objeto(bm, cor, nome)


def anel(r_ext, r_int, alt, pos, cor, lados=12, rot=(0, 0, 0), nome='anel'):
    """Tubo curto (anel com altura): colares, faixas do tatu, anéis de cauda."""
    bm = bmesh.new()
    fora_b, fora_t, dentro_b, dentro_t = [], [], [], []
    for k in range(lados):
        a = 2 * math.pi * k / lados
        c, s = math.cos(a), math.sin(a)
        fora_b.append(bm.verts.new((r_ext * c, r_ext * s, 0)))
        fora_t.append(bm.verts.new((r_ext * c, r_ext * s, alt)))
        dentro_b.append(bm.verts.new((r_int * c, r_int * s, 0)))
        dentro_t.append(bm.verts.new((r_int * c, r_int * s, alt)))
    for k in range(lados):
        j = (k + 1) % lados
        bm.faces.new((fora_b[k], fora_b[j], fora_t[j], fora_t[k]))
        bm.faces.new((dentro_b[j], dentro_b[k], dentro_t[k], dentro_t[j]))
        bm.faces.new((fora_t[k], fora_t[j], dentro_t[j], dentro_t[k]))
        bm.faces.new((fora_b[j], fora_b[k], dentro_b[k], dentro_b[j]))
    bmesh.ops.transform(bm, matrix=Matrix.Translation(pos) @ _rotacao(rot), verts=bm.verts)
    return _objeto(bm, cor, nome)


# --- peças orgânicas ---------------------------------------------------------------------------------------

def tubo(pontos, raios, cor, lados=6, achatar=(1.0, 1.0), pontas=True, nome='tubo'):
    """
    Loft facetado que passa por `pontos` [(x, y, z), ...] com um raio por ponto (número ou (rx, rz) para
    seção elíptica: rx = largura, rz = altura). Corpo de peixe, golfinho, serpente, lagarto, cauda, pescoço.
    Raio 0 na ponta fecha em bico (sem tampa). `achatar` multiplica todos os (rx, rz).
    Custo: 2·lados·(n−1) triângulos + tampas (lados−2 cada, só onde o raio não é 0).
    """
    pts = [Vector(p) for p in pontos]
    n = len(pts)
    rs = [(r, r) if isinstance(r, (int, float)) else tuple(r) for r in raios]
    rs = [(a * achatar[0], b * achatar[1]) for a, b in rs]
    bm = bmesh.new()
    aneis = []
    cima_ref = Vector((0, 0, 1))
    for i, p in enumerate(pts):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = (pts[i + 1] - pts[i - 1])
        t.normalize()
        lado = t.cross(cima_ref)
        if lado.length < 1e-4:
            lado = t.cross(Vector((0, 1, 0)))
        lado.normalize()
        cima = lado.cross(t).normalized()
        rx, rz = rs[i]
        if rx < 1e-6 and rz < 1e-6:
            aneis.append([bm.verts.new(p)])
            continue
        anel_v = []
        for k in range(lados):
            a = 2 * math.pi * k / lados + math.pi / lados
            anel_v.append(bm.verts.new(p + lado * (math.cos(a) * rx) + cima * (math.sin(a) * rz)))
        aneis.append(anel_v)
    for i in range(n - 1):
        A, B = aneis[i], aneis[i + 1]
        if len(A) == 1 and len(B) == 1:
            continue
        if len(A) == 1:
            for k in range(lados):
                bm.faces.new((A[0], B[(k + 1) % lados], B[k]))
        elif len(B) == 1:
            for k in range(lados):
                bm.faces.new((A[k], A[(k + 1) % lados], B[0]))
        else:
            for k in range(lados):
                bm.faces.new((A[k], A[(k + 1) % lados], B[(k + 1) % lados], B[k]))
    if pontas:
        if len(aneis[0]) > 1:
            bm.faces.new(list(reversed(aneis[0])))
        if len(aneis[-1]) > 1:
            bm.faces.new(aneis[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _objeto(bm, cor, nome)


def lamina(contorno, espessura, cor, pos=(0, 0, 0), rot=(0, 0, 0), nome='lamina'):
    """
    Placa fina com contorno 2D em (y, z) — a silhueta vista de lado, cabeça para -Y — com `espessura` em X,
    girada por `rot` e movida para `pos`. Nadadeiras dorsais, caudas de peixe, orelhas, cristas.
    Igual a prisma(eixo='X'), com nome mais claro para peças finas.
    """
    return prisma(contorno, espessura, pos, cor, eixo='X', rot=rot, nome=nome)


def olhos(pos, r, cor='olho', sep=None, lados=4, simetrico=True):
    """Par de olhos (octaedros pequenos, 8 tris cada). pos = olho do lado +X; o outro é espelhado em X."""
    x, y, z = pos
    for sx in ((1, -1) if simetrico else (1,)):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=True, segments=lados, radius1=r, radius2=r, depth=r)
        bmesh.ops.transform(bm, matrix=Matrix.Translation((x * sx, y, z)) @ Matrix.Rotation(math.pi / 2, 4, 'Y'),
                            verts=bm.verts)
        _objeto(bm, cor, 'olho')


def mancha(pos, tam, cor, rot=(0, 0, 0), nome='mancha'):
    """Octaedro achatado (8 tris): pintas, rosetas, listras curtas, manchas de plumagem. tam = (x, y, z) semi-eixos."""
    sx, sy, sz = tam if isinstance(tam, (tuple, list)) else (tam, tam, tam * 0.4)
    bm = bmesh.new()
    v = [bm.verts.new(c) for c in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    for i in range(4):
        a, b = v[i], v[(i + 1) % 4]
        bm.faces.new((a, b, v[4]))
        bm.faces.new((b, a, v[5]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(pos) @ _rotacao(rot) @ Matrix.Diagonal((sx, sy, sz, 1)),
                        verts=bm.verts)
    return _objeto(bm, cor, nome)


def na_superficie(centro, raios, ang, y):
    """Ponto na casca de um corpo elíptico de seção (rx, rz) centrado em `centro` (x, z), no ângulo `ang`
    (graus; 0 = lado +X, 90 = dorso) e na posição y. Devolve (pos, rot) para pôr uma `mancha` deitada na pele."""
    cx, cz = centro
    rx, rz = raios
    a = math.radians(ang)
    return (cx + rx * math.cos(a), y, cz + rz * math.sin(a)), (0, 90 - ang, 0)


def par(fn, *args, **kw):
    """Chama fn duas vezes espelhando em X: o 1º argumento-posição (tupla) e pontos de `pontos`/p1/p2."""
    def espelha(v):
        if isinstance(v, tuple) and len(v) == 3 and all(isinstance(c, (int, float)) for c in v):
            return (-v[0], v[1], v[2])
        if isinstance(v, list) and v and isinstance(v[0], tuple) and len(v[0]) == 3:
            return [(-p[0], p[1], p[2]) for p in v]
        return v
    fn(*args, **kw)
    args2 = [espelha(a) for a in args]
    kw2 = {k: (espelha(v) if k != 'rot' else (v[0], -v[1], -v[2])) for k, v in kw.items()}
    return fn(*args2, **kw2)


# ---------------------------------------------------------------------------------------------------------

def _aplicar_e_juntar():
    """Aplica modificadores, gira 180° em Z (frente -Y do Blender → -Z no glTF) e junta tudo num objeto."""
    giro = Matrix.Rotation(math.pi, 4, 'Z')
    for ob in _objetos:
        ob.data.transform(giro @ ob.matrix_world)
        ob.matrix_world = Matrix.Identity(4)
    corpo = _objetos[0]
    if len(_objetos) > 1:
        with bpy.context.temp_override(active_object=corpo, selected_editable_objects=_objetos,
                                       selected_objects=_objetos):
            bpy.ops.object.join()
    corpo.name = 'corpo'
    corpo.data.name = 'corpo'
    return corpo


def _normalizar(corpo):
    """Escala uniforme para a maior dimensão = ALVO, centro em x/y = 0 e base em z = 0."""
    vs = [v.co for v in corpo.data.vertices]
    lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    maior = max(hi - lo)
    s = ALVO / maior
    corpo.data.transform(Matrix.Diagonal((s, s, s, 1)) @
                         Matrix.Translation((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))
    for p in corpo.data.polygons:
        p.use_smooth = False
    corpo.data.validate()


def triangulos():
    total = 0
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH':
            ob.data.calc_loop_triangles()
            total += len(ob.data.loop_triangles)
    return total


GERADOR = 'kit-fauna-ameacada-lowpoly'


def _neutralizar_glb(caminho):
    """Troca asset.generator por um nome neutro e tira `extras` do JSON do .glb (sem mexer no buffer binário)."""
    with open(caminho, 'rb') as f:
        dados = f.read()
    tam = struct.unpack_from('<I', dados, 12)[0]
    js = json.loads(dados[20:20 + tam].decode('utf-8'))
    js.setdefault('asset', {})['generator'] = GERADOR

    def sem_extras(o):
        if isinstance(o, dict):
            o.pop('extras', None)
            for v in o.values():
                sem_extras(v)
        elif isinstance(o, list):
            for v in o:
                sem_extras(v)
    sem_extras(js)
    novo = json.dumps(js, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    novo += b' ' * (-len(novo) % 4)
    resto = dados[20 + tam:]
    total = 12 + 8 + len(novo) + len(resto)
    with open(caminho, 'wb') as f:
        f.write(struct.pack('<4sII', b'glTF', 2, total))
        f.write(struct.pack('<I4s', len(novo), b'JSON'))
        f.write(novo)
        f.write(resto)


def exportar(saida):
    corpo = _aplicar_e_juntar()
    _normalizar(corpo)
    tris = triangulos()
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=saida,
        export_format='GLB',
        use_selection=False,
        export_apply=True,
        export_cameras=False,
        export_lights=False,
        export_texcoords=False,
        export_normals=True,
        export_materials='EXPORT',
        export_yup=True,
        export_animations=False,
        export_extras=False,
    )
    _neutralizar_glb(saida)
    kb = os.path.getsize(saida) / 1024
    print('MODELO ' + json.dumps({'arquivo': os.path.basename(saida), 'tris': tris, 'kb': round(kb, 1)}))
    return tris


def gerar(arquivo_py, construir):
    """Monta e exporta o modelo de `arquivo_py` (src/<grupo>/<id>.py → models/<grupo>/<id>.glb)."""
    nome = os.path.splitext(os.path.basename(arquivo_py))[0]
    pasta = os.path.dirname(os.path.abspath(arquivo_py))
    raiz = os.path.dirname(os.path.dirname(pasta))
    saida = os.path.join(raiz, 'models', os.path.basename(pasta), nome + '.glb')
    limpar()
    construir()
    return exportar(saida)


def principal(arquivo_py, construir):
    """Chamado no fim de cada <id>.py: só gera quando o arquivo é o script do Blender (não ao importar)."""
    argv = sys.argv
    script = argv[argv.index('--python') + 1] if '--python' in argv else ''
    if os.path.abspath(script) == os.path.abspath(arquivo_py):
        gerar(arquivo_py, construir)
