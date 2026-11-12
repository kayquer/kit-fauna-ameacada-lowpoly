"""
Moldes dos primatas do kit (bugios, muriquis, macacos-aranha, barrigudos, micos-leões, saguis, macacos-prego,
macacos-de-cheiro, guigós, cuxiús e uacari). Uso nos scripts de espécie:

    from _moldes import mamiferos_primatas as M
    A = M.primata(corpo=0.5, alt=0.32, dorso='mamiferos_primatas_ruivo', cauda_forma='prensil', ...)
    M.barba(A, 'mamiferos_primatas_ruivo')

Pose comum: de pé nas quatro patas sobre z = 0, cabeça para -Y, cauda para +Y. `primata` devolve um dicionário de
pontos de referência (cabeça, ombros, quadris, raios do tronco, pontos da cauda) para os detalhes de cada espécie
(juba, tufos de orelha, barba, topete, máscara, manchas).
"""
import math

from mathutils import Vector

import lib as L

L.PALETA.update({
    'mamiferos_primatas_ruivo': '#b4472a',        # bugio-ruivo macho
    'mamiferos_primatas_ruivo_claro': '#d8803a',  # mãos ruivas dos guaribas
    'mamiferos_primatas_loiro': '#e2bf72',        # macaco-prego-galego, guigó-da-caatinga
    'mamiferos_primatas_creme': '#eee4cc',        # tufos dos saguis, testa
    'mamiferos_primatas_bege_muriqui': '#c9b48e', # pelagem dos muriquis
    'mamiferos_primatas_cinza_lanudo': '#7c7975', # barrigudo-cinzento
    'mamiferos_primatas_cinza_prateado': '#a9aaa6',
    'mamiferos_primatas_castanho_ruivo': '#8a4a26',
    'mamiferos_primatas_chocolate': '#5a3a26',
    'mamiferos_primatas_ouro_vivo': '#f29a1c',    # micos-leões
    'mamiferos_primatas_cara_vermelha': '#d0342c',  # uacari
    'mamiferos_primatas_pele_cinza': '#5d5552',   # rosto nu dos atelídeos
    'mamiferos_primatas_cutia': '#8f7a5c',        # cinza-amarronzado mesclado (agouti) dos guigós
    'mamiferos_primatas_amarelo_saimiri': '#e8b830',
})

# Formas da cauda: pontos (dy, dz) a partir da base, em unidades do comprimento (o traçado é reamostrado)
_FORMAS = {
    # preênsil dos atelídeos: sobe em arco atrás do corpo e enrola a ponta
    'prensil': [(0, 0), (0.2, 0.1), (0.32, 0.32), (0.34, 0.56), (0.26, 0.74), (0.12, 0.78), (0.06, 0.66)],
    # caída dos saguis, micos e guigós: desce atrás e a ponta encosta no chão
    'pendente': [(0, 0), (0.14, -0.05), (0.26, -0.22), (0.36, -0.46), (0.5, -0.62), (0.78, -0.68)],
    # macaco-prego: vai para trás, cai e a ponta enrola para baixo
    'arqueada': [(0, 0), (0.22, 0.04), (0.42, -0.04), (0.56, -0.2), (0.6, -0.36), (0.55, -0.46), (0.47, -0.44)],
    # uacari: curta e caída
    'curta': [(0, 0), (0.3, -0.25), (0.45, -0.7)],
    # cuxiú: grossa e peluda, em arco caído
    'peluda': [(0, 0), (0.28, 0.02), (0.52, -0.16), (0.68, -0.44), (0.74, -0.78)],
}


def _reamostrar(pts, n):
    """Pontos igualmente espaçados (pelo comprimento) ao longo de uma polilinha."""
    pts = [Vector(p) for p in pts]
    seg = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
    total = sum(seg)
    out = []
    for k in range(n):
        alvo = total * k / (n - 1)
        acc = 0.0
        for i, s in enumerate(seg):
            if acc + s >= alvo - 1e-9 or i == len(seg) - 1:
                t = 0 if s == 0 else min(1.0, (alvo - acc) / s)
                out.append(pts[i].lerp(pts[i + 1], t))
                break
            acc += s
    return out, total


def cauda(base, comp, r, forma, cor, ponta=None, ponta_frac=0.25, faixas=None, n=8, lados=5):
    """
    Cauda a partir de `base` (x, y, z) com comprimento ~`comp` e raio `r` na base. `ponta` = cor da ponta
    (fração `ponta_frac`); `faixas` = (cor_a, cor_b, n_faixas) para cauda anelada (saguis). Nunca desce do chão.
    """
    if faixas:
        n = max(n, 2 * faixas[2] + 1)
    ctrl = [(base[0], base[1] + dy, base[2] + dz) for dy, dz in _FORMAS[forma]]
    pts, total = _reamostrar(ctrl, n)
    escala = comp / total
    b = Vector(base)
    pts = [b + (p - b) * escala for p in pts]
    raios = []
    for i in range(n):
        t = i / (n - 1)
        if forma == 'peluda':
            rr = r * (0.75 + 0.55 * math.sin(math.pi * min(1, t * 1.3)))
        elif forma == 'prensil':
            rr = r * (1 - 0.7 * t)
        else:
            rr = r * (1 - 0.55 * t)
        raios.append(rr)
    if forma in ('pendente', 'curta', 'arqueada'):
        raios[-1] = 0.0
    for p, rr in zip(pts, raios):
        p.z = max(p.z, rr + 0.004)
    pts = [tuple(p) for p in pts]
    if faixas:
        ca, cb, nf = faixas
        # reamostra mais fino e alterna cores por trecho
        m = nf * 2
        idx = [round(i * (n - 1) / m) for i in range(m + 1)]
        for k in range(m):
            a, z = idx[k], idx[k + 1]
            if z <= a:
                continue
            L.tubo(pts[a:z + 1], raios[a:z + 1], ca if k % 2 == 0 else cb, lados=lados)
        return pts
    if ponta:
        corte = max(1, min(n - 2, round((n - 1) * (1 - ponta_frac))))
        L.tubo(pts[:corte + 1], raios[:corte + 1], cor, lados=lados)
        L.tubo(pts[corte:], raios[corte:], ponta, lados=lados)
    else:
        L.tubo(pts, raios, cor, lados=lados)
    return pts


def _membro(pts, r, cores, lados=5):
    """Pata em dois trechos (braço/antebraço ou coxa/perna); um tubo só quando as cores são iguais."""
    a, b, c = pts
    if cores[0] == cores[1]:
        L.tubo([a, b, c], [r * 1.1, r, r * 0.85], cores[0], lados=lados)
    else:
        L.tubo([a, b], [r * 1.1, r], cores[0], lados=lados)
        L.tubo([b, c], [r, r * 0.85], cores[1], lados=lados)


def primata(corpo=0.5, alt=0.32, alt_q=None, larg=0.11, espes=None, barriga=1.0, cabeca=0.1, esc_cab=(1, 1, 1),
            membro=0.032, cauda_comp=0.8, cauda_r=0.035, cauda_forma='prensil', cauda_lados=5,
            dorso='marrom', garupa=None, ventre=None, peito=None, cab=None, rosto='focinho', focinho=None,
            braco=None, antebraco=None, mao=None, coxa=None, perna=None, pe=None,
            cauda_cor=None, cauda_ponta=None, ponta_frac=0.25, cauda_faixas=None,
            orelha=None, orelha_tam=0.3, olho='olho', pescoco_baixo=0.0):
    """Primata quadrúpede de pé. Cores: dorso (frente do tronco), garupa (trás), cab, rosto, membros e cauda."""
    espes = espes or larg * 1.05
    zs = alt
    zh = alt_q if alt_q is not None else alt * 0.96
    ys, yh = -corpo / 2, corpo / 2
    garupa = garupa or dorso
    cab = cab or dorso
    braco = braco or dorso
    antebraco = antebraco or braco
    mao = mao or antebraco
    coxa = coxa or garupa
    perna = perna or coxa
    pe = pe or perna
    cauda_cor = cauda_cor or garupa
    orelha = orelha or rosto

    # tronco: peito (-Y) até a garupa (+Y), em dois trechos de cor
    zm = (zs + zh) / 2 + 0.01
    p0 = (0, ys - 0.12 * corpo, zs + 0.01)
    p1 = (0, ys, zs + 0.03)
    p2 = (0, 0, zm)
    p3 = (0, yh, zh + 0.02)
    p4 = (0, yh + 0.12 * corpo, zh)
    r0, r1 = (0.55 * larg, 0.55 * espes), (larg, espes)
    r2 = (larg * barriga, espes * barriga)
    r3, r4 = (larg * 0.95, espes * 0.95), (0.5 * larg, 0.5 * espes)
    if garupa == dorso:
        L.tubo([p0, p1, p2, p3, p4], [r0, r1, r2, r3, r4], dorso, lados=6)
    else:
        L.tubo([p0, p1, p2], [r0, r1, r2], dorso, lados=6)
        L.tubo([p2, p3, p4], [r2, r3, r4], garupa, lados=6)
    if ventre:
        L.tubo([(0, ys + 0.02, zs - 0.42 * espes), (0, yh - 0.02, zh - 0.42 * espes)],
               [(0.75 * larg, 0.6 * espes), (0.7 * larg, 0.55 * espes)], ventre, lados=6)
    if peito:
        L.mancha((0, ys - 0.1 * corpo, zs - 0.05 * espes), (0.62 * larg, 0.3 * larg, 0.75 * espes), peito,
                 rot=(-15, 0, 0))

    # patas (cotovelo para trás, joelho para a frente) e mãos/pés apoiados no chão
    x0 = larg * 0.62
    hm = membro * 0.9
    for sx in (1, -1):
        x = x0 * sx
        _membro([(x, ys + 0.01, zs - 0.25 * espes), (x + 0.008 * sx, ys + 0.04, zs * 0.5), (x, ys - 0.01, hm)],
                membro, (braco, antebraco))
        L.caixa((membro * 2.2, membro * 2.8, membro), (x, ys - 0.02, 0), mao)
        _membro([(x, yh - 0.01, zh - 0.25 * espes), (x + 0.008 * sx, yh - 0.16 * zh, zh * 0.55), (x, yh + 0.025, hm)],
                membro * 1.1, (coxa, perna))
        L.caixa((membro * 2.2, membro * 3.8, membro), (x, yh - 0.01, 0), pe)

    # cabeça à frente dos ombros, rosto achatado, olhos para a frente
    c = cabeca
    sx_, sy_, sz_ = esc_cab
    hy = ys - 0.12 * corpo - c * 0.7 * sy_
    hz = zs + 0.35 * espes + c * 0.45 - pescoco_baixo
    L.esfera(c, (0, hy, hz), cab, escala=esc_cab)
    L.esfera(0.68 * c, (0, hy - 0.55 * c * sy_, hz - 0.05 * c), rosto, escala=(sx_, 0.85, sz_ * 0.95))
    if focinho:
        L.mancha((0, hy - 1.12 * c * sy_, hz - 0.32 * c), (0.3 * c, 0.16 * c, 0.2 * c), focinho)
    L.olhos((0.3 * c * sx_, hy - 1.12 * c * sy_, hz + 0.14 * c), 0.15 * c, olho)
    if orelha_tam:
        k = orelha_tam
        L.par(L.mancha, (0.92 * c * sx_, hy + 0.05 * c, hz + 0.18 * c), (0.05 * c, k * c, 1.15 * k * c), orelha)

    base = (0, yh + 0.1 * corpo, zh + 0.02)
    pts = cauda(base, cauda_comp, cauda_r, cauda_forma, cauda_cor, ponta=cauda_ponta, ponta_frac=ponta_frac,
                faixas=cauda_faixas, lados=cauda_lados)
    return dict(c=(0, hy, hz), r=c, esc=esc_cab, ys=ys, yh=yh, zs=zs, zh=zh, larg=larg, espes=espes, x0=x0,
                membro=membro, corpo=corpo, cauda=pts)


# --- detalhes por espécie ----------------------------------------------------------------------------------

def _ponto_cab(A, fx, fy, fz):
    _, hy, hz = A['c']
    sx, sy, sz = A['esc']
    r = A['r']
    return (fx * r * sx, hy + fy * r * sy, hz + fz * r * sz)


def juba(A, cor, tam=1.38, ombros=True):
    """Juba dos micos-leões: pelagem cheia em volta da cabeça (o rosto fica à frente) e caindo nos ombros."""
    r = A['r']
    L.esfera(r * tam, _ponto_cab(A, 0, 0.38, 0.08), cor, escala=(1.0, 0.8, 1.0))
    if ombros:
        L.tubo([_ponto_cab(A, 0, 0.6, 0.0), (0, A['ys'] + 0.02, A['zs'] + 0.03)],
               [(r * 1.0, r * 0.95), (A['larg'] * 1.08, A['espes'] * 1.08)], cor, lados=6)


def tufos(A, cor, tam=1.0, abre=25):
    """Tufos de orelha em leque dos saguis (placas verticais saindo dos lados da cabeça)."""
    r = A['r']
    L.par(L.mancha, _ponto_cab(A, 1.0, 0.1, 0.25), (0.04 * r, 0.42 * r * tam, 0.7 * r * tam), cor,
          rot=(0, abre, 0))


def barba(A, cor, tam=1.0):
    """Barba/papo volumoso sob a mandíbula (bugios, guaribas, cuxiús)."""
    r = A['r']
    L.esfera(0.62 * r * tam, _ponto_cab(A, 0, -0.45, -0.72), cor, escala=(0.95, 0.85, 1.25))


def capuz(A, cor, frente=0.1, alto=0.3):
    """Boné de outra cor no alto da cabeça (macacos-prego, macaco-de-cheiro, testa de guigós)."""
    r = A['r']
    sx, sy, sz = A['esc']
    L.esfera(r * 0.93, _ponto_cab(A, 0, frente, alto), cor, escala=(sx * 1.02, sy * 1.0, sz * 0.8))


def topete(A, cor, alt=0.9, larg=0.45, y=-0.05):
    """Crista de pelos em leque no alto da cabeça, de frente para trás (macaco-prego-de-crista)."""
    r = A['r']
    a = alt * r
    contorno = [(-0.55 * r, 0), (-0.45 * r, 0.6 * a), (-0.1 * r, a), (0.3 * r, 0.8 * a), (0.65 * r, 0.1 * a),
                (0.5 * r, -0.2 * r)]
    L.lamina(contorno, larg * r, cor, pos=_ponto_cab(A, 0, y, 0.62))


def chifrinhos(A, cor, alt=0.6):
    """Par de tufos em ponta no alto da testa (macacos-prego com 'chifres' de pelo)."""
    r = A['r']
    L.par(L.cone, 0.22 * r, alt * r, _ponto_cab(A, 0.38, -0.1, 0.72), cor, lados=4, rot=(-10, 18, 0))


def temporas(A, cor, tam=1.0):
    """Os dois volumes de pelo sobre as têmporas dos cuxiús."""
    r = A['r']
    L.par(L.esfera, 0.42 * r * tam, _ponto_cab(A, 0.48, 0.15, 0.62), cor, escala=(1.0, 1.0, 0.95))


def mascara(A, cor, tam=1.0):
    """Anéis claros em volta dos olhos (macaco-de-cheiro); placas na frente do rosto, atrás dos olhos."""
    r = A['r']
    sx, sy, sz = A['esc']
    _, hy, hz = A['c']
    L.par(L.mancha, (0.3 * r * sx, hy - 1.08 * r * sy, hz + 0.16 * r), (0.24 * r * tam, 0.08 * r, 0.26 * r * tam),
          cor)


def faixa_testa(A, cor, alt=0.42):
    """Faixa da testa (guigós: testa preta; coatá: testa branca), placa curva na frente do alto da cabeça."""
    r = A['r']
    sx, sy, sz = A['esc']
    _, hy, hz = A['c']
    L.mancha((0, hy - 0.95 * r * sy, hz + alt * r * sz), (0.62 * r * sx, 0.2 * r, 0.22 * r), cor, rot=(-35, 0, 0))


def manchas_dorso(A, cor, n, tam, seed=1, y=(-0.4, 0.45), ang=(25, 155)):
    """Manchas deitadas na pele do tronco (sela dourada, pelagem mesclada)."""
    import random
    rnd = random.Random(seed)
    zc = (A['zs'] + A['zh']) / 2 + 0.01
    for _ in range(n):
        yy = rnd.uniform(*y) * A['corpo']
        pos, rot = L.na_superficie((0, zc), (A['larg'] * 1.0, A['espes'] * 1.0), rnd.uniform(*ang), yy)
        L.mancha(pos, tam, cor, rot=rot)


def sela(A, cor, frente=-0.15, tras=0.45, escala=1.04):
    """Capa de cor sobre o dorso (sela dourada/castanha): meia casca por cima do tronco."""
    ys, yh = A['ys'], A['yh']
    zs, zh = A['zs'], A['zh']
    zm = (zs + zh) / 2 + 0.01
    lg, es = A['larg'] * escala, A['espes'] * escala
    ya, yb = frente * A['corpo'], tras * A['corpo']

    def z_em(y):
        return zm + (zs + 0.03 - zm) * (-y / (-ys)) if y < 0 else zm + (zh + 0.02 - zm) * (y / yh)
    L.tubo([(0, ya, z_em(ya) + es * 0.25), (0, (ya + yb) / 2, z_em((ya + yb) / 2) + es * 0.25),
            (0, yb, z_em(yb) + es * 0.25)],
           [(lg * 0.8, es * 0.7), (lg * 0.92, es * 0.8), (lg * 0.75, es * 0.68)], cor, lados=6)
