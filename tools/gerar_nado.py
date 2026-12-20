"""Gera clipes por perfil anatômico por morph targets glTF, sem dependências externas."""
import json
import math
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'animated'


BORBOLETAS = set("""
asa_de_vidro borboleta_azul borboleta_burchellanus borboleta_cymo borboleta_da_praia
borboleta_deiphile borboleta_geraensis borboleta_glaucope borboleta_gyrtone borboleta_harmonia
borboleta_hirlanda borboleta_karschina borboleta_nattereri borboleta_ornamentalis
borboleta_ovifera borboleta_palha borboleta_rhezia borboleta_suprema borboleta_theano
diabinha_mourei diabinha_roscius diabinha_zonia fadinha_aethesa fadinha_belphegor
fadinha_catiena fadinha_julia fadinha_ohausi fadinha_praeclarus mariposa_esfinge
mariposa_monticola morfo_epistrophus morfo_menelaus rabo_de_andorinha_bunichus
rabo_de_andorinha_himeros rabo_de_andorinha_tros
""".split())

QUADRUPEDES = set("""
cachorro_do_mato_de_orelhas_curtas cachorro_vinagre gato_do_mato_grande gato_do_mato_guttulus
gato_do_mato_tigrinus gato_maracaja gato_mourisco gato_palheiro lobo_guara onca_parda
raposa_do_campo anta ariranha queixada cervo_do_pantanal veado_campeiro veado_mao_curta
veado_mateiro_pequeno
""".split())


def generate(key, style, length, action):
    raw = (ROOT / 'models' / (key + '.glb')).read_bytes()
    n = struct.unpack_from('<I', raw, 12)[0]
    doc = json.loads(raw[20:20+n])
    buf = bytearray(raw[28+n:])
    views, acc = doc['bufferViews'], doc['accessors']
    assert len(doc['meshes']) == 1 and 'matrix' not in doc['nodes'][0]
    mesh = doc['meshes'][0]

    def append(rows):
        rows = list(rows)
        dims = len(rows[0])
        offset = len(buf)
        for row in rows:
            buf.extend(struct.pack('<' + 'f'*dims, *row))
        views.append(dict(buffer=0, byteOffset=offset, byteLength=len(buf)-offset))
        acc.append(dict(bufferView=len(views)-1, componentType=5126, count=len(rows),
                        type='VEC3' if dims == 3 else 'SCALAR',
                        min=list(map(min, zip(*rows))), max=list(map(max, zip(*rows)))))
        return len(acc)-1

    def positions(prim):
        a = acc[prim['attributes']['POSITION']]
        view = views[a['bufferView']]
        base = view.get('byteOffset', 0) + a.get('byteOffset', 0)
        assert a['componentType'] == 5126
        return [struct.unpack_from('<fff', buf, base+i*view.get('byteStride', 12)) for i in range(a['count'])]

    parts = [positions(p) for p in mesh['primitives']]
    pts = [v for part in parts for v in part]
    lo, hi = min(v[2] for v in pts), max(v[2] for v in pts)
    width = max(abs(v[0]) for v in pts)

    height = max(v[1] for v in pts)
    def delta(v, phase):
        x, y, z = v
        u = (z-lo)/(hi-lo)
        h, w = y/height, abs(x)/width
        wave = math.sin(phase)
        # A mesma função em todos os materiais mantém marcas e olhos na superfície.
        if style in ('asas', 'voo', 'nadadeiras'):
            angle = {'asas': .65, 'voo': .27, 'nadadeiras': .38}[style]
            arm = max(0, abs(x)-width*.16)
            return (0, arm*math.sin(angle)*wave, .03*w*w*math.cos(phase))
        if style in ('ave', 'borboleta', 'quadrupede'):
            # A porção inferior (poleiro e pés) fica imóvel.
            neck = max(0, (h-.56)/.44)**2
            return (.043*neck*wave, .014*neck*math.sin(phase+.7), -.04*x*neck*wave)
        if style == 'anfibio':
            throat = max(0,1-abs(u-.22)*3)*math.sin(phase+.6)
            return (.08*x*h*wave, .032*h*wave, -.042*throat*h)
        if style == 'serpente':
            return (.026*h*math.sin(phase-4*u), .014*h*math.cos(phase-3*u), .012*h*wave)
        if style == 'cauda':
            return (.068*u**3*math.sin(phase-3*u), .019*h*(1-u)*wave, 0)
        if style == 'mamifero':
            chest = math.exp(-18*(u-.38)**2)*h
            return (.058*x*chest*wave + .027*h*h*(1-u)*math.cos(phase),
                    .015*chest*wave, -.018*h*h*(1-u)*math.cos(phase))
        if style == 'corrente':
            return (.047*h*h*math.sin(phase+3*z), .01*h*wave, .02*h*h*math.cos(phase))
        if style == 'polipos':
            return (0, .008*h*math.sin(phase+12*x+8*z), 0)
        if style == 'radial':
            return (0, .026*(w*w+abs(2*u-1)**2)*(.55+.45*math.sin(phase+5*x)), 0)
        if style == 'ereto':
            return (.04*h*wave, .017*math.cos(phase), .02*h*math.sin(phase+.8))
        if style == 'invertebrado':
            return (.029*h*math.sin(phase-4*u), .018*h*wave, -.018*h*(1-u)*wave)
        if style == 'disco':
            return (0, .105*(abs(x)/width)**2 * math.sin(phase-2.5*u), 0)
        # Amplitude pequena na cabeça, máxima na cauda. A onda viaja para trás.
        bend = (.009*(1-u)**3 + .105*u**3)*math.sin(phase-4.3*u)
        return (0, bend, 0) if style == 'vertical' else (bend, 0, 0)

    mesh['weights'] = [0.0]*4
    for prim, points in zip(mesh['primitives'], parts):
        prim['targets'] = [dict(POSITION=append(delta(v, i*math.pi/2) for v in points)) for i in range(4)]
    doc['animations'] = []
    period = min(3.6, .7 + .55*math.sqrt(length))
    period *= {'ave':2.2,'mamifero':3.2,'anfibio':1.7,'asas':.62,'serpente':2.8,
               'corrente':3,'polipos':4,'radial':3,'invertebrado':1.8}.get(style,1)
    for name, factor, speed in [('Repouso', .25, 2), (action, 1, 1)]:
        times = append((i*period*speed/32,) for i in range(33))
        weights = []
        for i in range(33):
            phase = math.tau*(i % 32)/32
            weights.extend((factor*max(0, math.cos(phase-j*math.pi/2)),) for j in range(4))
        sampler = dict(input=times, output=append(weights), interpolation='LINEAR')
        channel = dict(sampler=0, target=dict(node=0, path='weights'))
        doc['animations'].append(dict(name=name, channels=[channel], samplers=[sampler]))
    doc['buffers'][0]['byteLength'] = len(buf)
    data = json.dumps(doc, separators=(',', ':')).encode()
    data += b' ' * (-len(data) % 4)
    path = OUT / (key + '.glb')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(struct.pack('<4sIIII', b'glTF', 2, 28+len(data)+len(buf), len(data), 0x4e4f534a)
                     + data + struct.pack('<I4s', len(buf), b'BIN\0') + buf)


def profile(item):
    name, group, desc = item['id'], item['categoria'], item['descricao'].lower()
    if group == 'invertebrados' and (name in BORBOLETAS or name in {
            'libelula_eduardoi', 'libelula_januaria', 'libelula_petiense', 'libelula_tessellata',
            'urucu_nordestina'}):
        return 'asas_rigidas', 'Bater asas'
    if group == 'mamiferos' and name in QUADRUPEDES:
        return 'quadrupede', 'Caminhar'
    if group == 'peixes':
        if name.startswith('cavalo_marinho'):
            return 'ereto', 'Flutuar'
        return ('disco' if name.startswith(('raia_', 'arraia_')) else 'lateral'), 'Nadar'
    if group == 'aves':
        if any(token in desc for token in ('planando', 'em voo', 'voando', 'asas abertas')):
            return 'voo', 'Bater asas'
        return 'ave', 'Observar'
    if group == 'mamiferos':
        if name.startswith(('baleia_', 'boto_', 'peixe_boi_', 'cachalote', 'toninha')):
            return 'vertical', 'Nadar'
        if name.startswith('morceg'):
            return 'voo', 'Bater asas'
        return 'mamifero', 'Respirar'
    if group == 'anfibios':
        return ('cauda','Ondular') if name=='salamandra' else ('anfibio','Respirar')
    if group == 'repteis':
        if name.startswith(('tartaruga_', 'cagado_')):
            return 'nadadeiras', 'Nadar'
        if name.startswith(('cobra', 'cobrinha', 'jarara', 'jiboi', 'falsa_coral', 'parelheira', 'fura_terra')):
            return 'serpente', 'Ondular'
        return 'cauda', 'Mover cauda'
    if name.startswith(('borboleta_', 'fadinha_', 'diabinha_', 'mariposa_', 'morfo_', 'asa_de_', 'rabo_de_', 'urucu_')) or 'asas abertas' in desc:
        return 'asas', 'Bater asas'
    if name.startswith('coral_'):
        return 'polipos', 'Pulsação ilustrativa'
    if name.startswith(('anemona_', 'ourico_')):
        return 'corrente', 'Correnteza'
    if name.startswith('estrela_'):
        return 'radial', 'Flexionar braços'
    return 'invertebrado', 'Explorar'


def expand(index):
    catalog = json.loads((ROOT / 'models/catalogo.json').read_text(encoding='utf8'))
    for key, item in catalog.items():
        if key in {'peixes/mero', 'mamiferos/onca_pintada', 'mamiferos/mico_leao_dourado',
                   'aves/arara_azul_de_lear', 'aves/ararinha_azul', 'repteis/tartaruga_cabecuda'}:
            continue
        style, action = profile(item)
        if style in ('ave', 'asas_rigidas', 'quadrupede'):
            if key not in index or not (OUT / (key + '.glb')).exists():
                raise RuntimeError('Execute src/gerar_animados.py no Blender primeiro')
            continue
        generate(key, style, item['tamanho_real_m'], action)
        index[key] = action
    (OUT / 'index.json').write_text(json.dumps(index, indent=2, ensure_ascii=False)+'\n', encoding='utf8')
    print(len(index), 'espécies animadas')


if __name__ == '__main__':
    expand(json.loads((OUT / 'index.json').read_text(encoding='utf8')))
