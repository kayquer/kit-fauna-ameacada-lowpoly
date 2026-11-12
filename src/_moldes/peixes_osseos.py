"""
Moldes dos peixes ósseos (garoupas, pargos, papagaios, donzelas, atum, marlins, bagres, cascudos, peixes anuais,
cavalos-marinhos). Uso num script de espécie:

    from _moldes import peixes_osseos as M
    c = M.corpo(M.perfil(2.0, 0.45, 0.2, 'perca'), 'pardo', ventre='creme_ventre')
    M.dorsal(c, [(-0.5, 0), (-0.4, 0.2), (0.4, 0.15), (0.6, 0)], 'pardo')
    M.cauda(c, 'truncada', 0.4, 0.35, 'pardo')

Convenção: cabeça para -Y, corpo ao longo de Y, centro do corpo em z ≈ 0,5. `Corpo` guarda as seções
(y, zc, rx, rz) e sabe onde fica a pele (`sup`), o dorso (`topo`) e o ventre (`base`) em qualquer y, para
encaixar nadadeiras, olhos e manchas sem peças flutuando.
"""
import math
import random

from mathutils import Matrix, Vector

import lib as L

L.PALETA.update({
    'peixes_osseos_garoupa': '#8a4a2e',        # pardo-avermelhado das garoupas
    'peixes_osseos_garoupa_ventre': '#e0904a',
    'peixes_osseos_pargo': '#d9514e',
    'peixes_osseos_pargo_ventre': '#f4c2b0',
    'peixes_osseos_atum': '#1c2c5e',
    'peixes_osseos_prata': '#dfe5ea',
    'peixes_osseos_marlin': '#1d3f86',
    'peixes_osseos_azul_papagaio': '#3c8aa8',
    'peixes_osseos_verde_papagaio': '#2ea77c',
    'peixes_osseos_tetra': '#e8643a',
    'peixes_osseos_cascudo': '#3a3128',
    'peixes_osseos_areia': '#c9b48a',
    'peixes_osseos_bagre': '#7c838c',
    'peixes_osseos_rosado': '#ecc8b4',
    'peixes_osseos_palido': '#f1dfae',
    'peixes_osseos_neon_azul': '#2ec4f0',
    'peixes_osseos_dourado_peixe': '#d8b04a',
    'peixes_osseos_cinza_garoupa': '#5c5f66',
    'peixes_osseos_oliva_claro': '#a7a66a',
    'peixes_osseos_rosa_salmao': '#f08a7a',
})

# Perfis normalizados: (t ao longo do corpo 0 = focinho, 1 = pedúnculo; altura relativa; largura relativa)
_PERFIS = {
    'perca': [(0, .22, .25), (.08, .62, .62), (.26, .96, .95), (.5, 1, 1), (.74, .74, .72), (.92, .42, .42),
              (1, .34, .32)],
    'alto': [(0, .28, .3), (.08, .74, .62), (.28, 1, .95), (.52, 1, 1), (.76, .68, .7), (.92, .36, .4),
             (1, .3, .3)],
    'papagaio': [(0, .42, .4), (.07, .78, .75), (.25, 1, .96), (.5, .98, 1), (.75, .7, .72), (.92, .4, .4),
                 (1, .33, .32)],
    'fusiforme': [(0, .14, .14), (.08, .56, .52), (.3, .95, .92), (.55, 1, 1), (.8, .58, .58), (.94, .2, .22),
                  (1, .12, .15)],
    'alongado': [(0, .4, .42), (.06, .82, .82), (.2, 1, 1), (.5, .96, .9), (.8, .72, .62), (1, .46, .36)],
    'bagre': [(0, .36, .55), (.07, .62, .92), (.2, .88, 1), (.42, 1, .88), (.7, .75, .6), (.9, .45, .36),
              (1, .32, .26)],
    'cascudo': [(0, .25, .62), (.08, .55, .95), (.25, .9, 1), (.45, 1, .85), (.7, .62, .52), (.9, .38, .32),
                (1, .3, .24)],
}


def perfil(comp, alt, larg, forma='perca', z=0.5, base_plana=False, y0=None):
    """Seções (y, zc, rx, rz) de um corpo de comprimento `comp` (sem a cauda), meia-altura `alt` e meia-largura
    `larg` máximas. base_plana=True apoia o ventre numa linha reta (cascudos, bagres de fundo)."""
    y0 = -comp / 2 if y0 is None else y0
    sec = []
    for t, h, w in _PERFIS[forma]:
        rz, rx = alt * h, larg * w
        zc = (z - alt + rz) if base_plana else z
        sec.append((y0 + t * comp, zc, rx, rz))
    return sec


class Corpo:
    """Corpo de seção elíptica que passa pelas `secoes`; consulta a pele em qualquer y."""

    def __init__(self, secoes):
        self.secoes = secoes
        self.y0, self.y1 = secoes[0][0], secoes[-1][0]

    def em(self, y):
        s = self.secoes
        if y <= s[0][0]:
            return s[0][1:]
        for a, b in zip(s, s[1:]):
            if a[0] <= y <= b[0]:
                f = (y - a[0]) / (b[0] - a[0]) if b[0] != a[0] else 0
                return tuple(a[i] + (b[i] - a[i]) * f for i in (1, 2, 3))
        return s[-1][1:]

    def topo(self, y):
        zc, rx, rz = self.em(y)
        return zc + rz

    def base(self, y):
        zc, rx, rz = self.em(y)
        return zc - rz

    def sup(self, ang, y, fora=1.0):
        """(pos, rot) na pele no ângulo `ang` (0 = flanco +X, 90 = dorso, -90 = ventre) para L.mancha."""
        zc, rx, rz = self.em(y)
        return L.na_superficie((0, zc), (rx * fora, rz * fora), ang, y)

    def ponto(self, ang, y, fora=1.0):
        return self.sup(ang, y, fora)[0]


def corpo(secoes, cor, ventre=None, lados=8, faixa_ventre=0.42, dorso=None):
    """Tronco (L.tubo) + ventre claro opcional (tubo menor, mais baixo, que aflora no terço de baixo) e dorso
    escuro opcional (aflora no terço de cima). Devolve um Corpo."""
    L.tubo([(0, y, zc) for y, zc, rx, rz in secoes], [(rx, rz) for y, zc, rx, rz in secoes], cor, lados=lados)
    meio = secoes[1:-1]
    if ventre:
        L.tubo([(0, y, zc - faixa_ventre * rz) for y, zc, rx, rz in meio],
               [(rx * 0.95, rz * 0.62) for y, zc, rx, rz in meio], ventre, lados=lados)
    if dorso:
        L.tubo([(0, y, zc + faixa_ventre * rz) for y, zc, rx, rz in meio],
               [(rx * 0.95, rz * 0.62) for y, zc, rx, rz in meio], dorso, lados=lados)
    return Corpo(secoes)


# --- nadadeiras -------------------------------------------------------------------------------------------

def dorsal(c, perfil_, cor, esp=0.02, emb=0.25):
    """Nadadeira sobre o dorso. perfil_ = [(y, altura acima do dorso), ...] de frente para trás; a base afunda
    `emb`·rz no corpo para não descolar."""
    base = [(y, c.topo(y) - emb * c.em(y)[2]) for y, h in perfil_]
    topo = [(y, c.topo(y) + h) for y, h in reversed(perfil_) if h > 0]
    return L.lamina(base + topo, esp, cor)


def anal(c, perfil_, cor, esp=0.02, emb=0.25):
    """Nadadeira sob o ventre (anal), mesmo formato de `dorsal`, para baixo."""
    base = [(y, c.base(y) + emb * c.em(y)[2]) for y, h in perfil_]
    fundo = [(y, c.base(y) - h) for y, h in reversed(perfil_) if h > 0]
    return L.lamina(base + fundo, esp, cor)


def cauda(c, tipo, comp, alt, cor, esp=0.025, dz=0.0, y=None):
    """Nadadeira caudal presa ao pedúnculo: 'truncada', 'arredondada', 'forcada', 'lunada', 'lanceolada'
    (pontuda), 'emarginada'. comp = comprimento para trás; alt = meia-altura dos lobos."""
    y = c.y1 if y is None else y
    zc, rx, rz = c.em(y)
    p = rz * 0.9
    a, H = comp, alt
    formas = {
        'truncada': [(-0.06 * a, -p), (0.8 * a, -H), (a, -H * 0.9), (a, H * 0.9), (0.8 * a, H), (-0.06 * a, p)],
        'emarginada': [(-0.06 * a, -p), (0.85 * a, -H), (a, -H * 0.95), (0.85 * a, 0), (a, H * 0.95),
                       (0.85 * a, H), (-0.06 * a, p)],
        'arredondada': [(-0.06 * a, -p), (0.55 * a, -H), (0.9 * a, -H * 0.6), (a, 0), (0.9 * a, H * 0.6),
                        (0.55 * a, H), (-0.06 * a, p)],
        'forcada': [(-0.06 * a, -p), (a, -H), (0.95 * a, -H * 0.8), (0.45 * a, 0), (0.95 * a, H * 0.8), (a, H),
                    (-0.06 * a, p)],
        'lunada': [(-0.06 * a, -p), (0.45 * a, -H * 0.45), (a, -H), (0.72 * a, -H * 0.55), (0.42 * a, 0),
                   (0.72 * a, H * 0.55), (a, H), (0.45 * a, H * 0.45), (-0.06 * a, p)],
        'lanceolada': [(-0.06 * a, -p), (0.4 * a, -H), (a, 0), (0.4 * a, H), (-0.06 * a, p)],
    }
    return L.lamina([(y + u, zc + dz + v) for u, v in formas[tipo]], esp, cor)


def peitoral(c, y, comp, alt, cor, abre=25, dz=-0.25, forma='arredondada', esp=0.015, recuo=0.8):
    """Par de peitorais logo atrás do opérculo, abertas `abre` graus para fora. forma: 'arredondada',
    'longa' (foice, atuns e marlins), 'leque' (cascudos e blênios)."""
    zc, rx, rz = c.em(y)
    a, H = comp, alt
    formas = {
        'arredondada': [(0, -H * 0.3), (0.55 * a, -H * 0.6), (a, -H * 0.15), (0.85 * a, H * 0.35), (0.1 * a, H * 0.4)],
        'longa': [(0, -H * 0.3), (a, -H * 0.9), (0.95 * a, -H * 0.7), (0.15 * a, H * 0.4)],
        'leque': [(0, -H * 0.2), (0.3 * a, -H * 0.5), (a, -H * 0.3), (0.95 * a, H * 0.3), (0.1 * a, H * 0.3)],
    }
    contorno = formas[forma]
    return L.par(L.lamina, contorno, esp, cor, pos=(rx * recuo, y, zc + dz * rz), rot=(0, 0, -abre))


def pelvica(c, y, comp, alt, cor, abre=15, esp=0.015):
    """Par de pélvicas sob o peito, inclinadas para trás e para baixo."""
    zc, rx, rz = c.em(y)
    contorno = [(0, 0.03 * alt), (0.5 * comp, -alt), (comp, -alt * 0.85), (0.4 * comp, 0)]
    return L.par(L.lamina, contorno, esp, cor, pos=(rx * 0.35, y, zc - rz * 0.8), rot=(0, 0, -abre))


def olhos(c, y, r, ang=30, iris=None, fora=0.97):
    """Par de olhos na pele (ang a partir do flanco), com anel de íris colorido opcional."""
    pos, rot = c.sup(ang, y, fora)
    if iris:
        L.par(L.mancha, pos, (r * 1.7, r * 1.7, r * 0.5), iris, rot=rot)
    L.olhos(pos, r)


def boca(c, larg, alt, cor, dz=-0.15, prof=None):
    """Lábios/boca na ponta do focinho (caixa estreita). dz = deslocamento relativo à meia-altura do focinho."""
    zc, rx, rz = c.em(c.y0)
    prof = alt * 1.5 if prof is None else prof
    return L.caixa((larg, prof, alt), (0, c.y0 + prof * 0.2, zc + dz * c.em(c.y0 + 0.05)[2] - alt / 2), cor)


def manchas(c, n, tam, cor, y0, y1, ang=(-60, 85), seed=1, fora=1.0, lados_ambos=True):
    """`n` manchas espalhadas nos dois flancos entre y0 e y1 e entre os ângulos `ang`."""
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(*ang)
        if lados_ambos and i % 2:
            a = 180 - a
        y = rnd.uniform(y0, y1)
        t = tam if not callable(tam) else tam(rnd)
        pos, rot = c.sup(a, y, fora)
        L.mancha(pos, t, cor, rot=rot)


def grade_manchas(c, ys, angs, tam, cor, fora=1.0, desloca=True):
    """Manchas em grade regular (pintas em fileiras): todas as combinações de y em `ys` e ângulo em `angs`,
    nos dois flancos; `desloca` alterna meio passo entre fileiras."""
    passo = (ys[1] - ys[0]) if len(ys) > 1 else 0
    for j, a in enumerate(angs):
        for y in ys:
            yy = y + (passo / 2 if desloca and j % 2 else 0)
            if yy > ys[-1] + 1e-6:
                continue
            for aa in (a, 180 - a):
                pos, rot = c.sup(aa, yy, fora)
                L.mancha(pos, tam, cor, rot=rot)


def faixa(c, y, larg, cor, fora=1.04, lados=8):
    """Faixa vertical que dá a volta no corpo (luva curta de tubo um pouco maior que o corpo)."""
    ya, yb = y - larg / 2, y + larg / 2
    sa, sb = c.em(ya), c.em(yb)
    return L.tubo([(0, ya, sa[0]), (0, yb, sb[0])], [(sa[1] * fora, sa[2] * fora), (sb[1] * fora, sb[2] * fora)],
                  cor, lados=lados, pontas=False)


def barra(c, y, larg, cor, ang=(-50, 90), n=4, esp=0.012, fora=1.0):
    """Barra vertical só nos flancos (do ângulo ang[0] ao dorso), feita de manchas empilhadas."""
    passo = (ang[1] - ang[0]) / max(n - 1, 1)
    for i in range(n):
        a = ang[0] + passo * i
        zc, rx, rz = c.em(y)
        alt = math.radians(passo) * (rx + rz) * 0.42
        for aa in (a, 180 - a):
            pos, rot = c.sup(aa, y, fora)
            L.mancha(pos, (alt, larg / 2, esp), cor, rot=rot)


def listra(c, ang, y0, y1, larg, cor, n=5, esp=0.01, fora=1.0):
    """Listra longitudinal contínua nos dois flancos: um tubo fino de 4 lados que corre colado na pele no
    ângulo `ang`, de y0 a y1, com `n` + 1 pontos. larg = meia-largura da listra."""
    a = math.radians(ang)
    rx = larg * abs(math.sin(a)) + esp
    rz = larg * abs(math.cos(a)) + esp
    for aa in (ang, 180 - ang):
        pts = [c.ponto(aa, y0 + (y1 - y0) * i / n, fora) for i in range(n + 1)]
        L.tubo(pts, [(rx, rz)] * (n + 1), cor, lados=4)


def barbilhoes(pares, cor, r=0.008):
    """Barbilhões (cano fino de 3 lados) espelhados: pares = [((x, y, z) raiz, (x, y, z) ponta), ...]."""
    for p1, p2 in pares:
        L.par(L.cano, p1, p2, r, cor, lados=3, r2=r * 0.4)


def girar(ob, rot, pivo=(0, 0, 0)):
    """Gira uma peça já criada em torno de `pivo` (graus, ordem da lib)."""
    m = Matrix.Translation(pivo) @ L._rotacao(rot) @ Matrix.Translation(-Vector(pivo))
    ob.data.transform(m)
    return ob


# --- planos de corpo completos -------------------------------------------------------------------------

def peixe_perca(comp, alt, larg, cor, ventre=None, forma='perca', cauda_tipo='truncada', cauda_comp=None,
                cauda_alt=None, cor_nadadeira=None, dorsal_perfil=None, anal_perfil=None, olho=0.035, iris=None,
                boca_cor=None, peitoral_cor=None, lados=8, z=0.5, dorso=None, cauda_borda=None):
    """Peixe de recife/costeiro (garoupa, pargo, donzela, papagaio, acará): corpo, dorsal longa, anal, cauda,
    peitorais, pélvicas, olhos e boca. Perfis de dorsal/anal em frações do comprimento (t, altura relativa a
    `alt`). Devolve o Corpo para os detalhes da espécie."""
    cn = cor_nadadeira or cor
    c = corpo(perfil(comp, alt, larg, forma, z=z), cor, ventre=ventre, lados=lados, dorso=dorso)
    y0 = c.y0

    def conv(pf):
        return [(y0 + t * comp, h * alt) for t, h in pf]
    dorsal(c, conv(dorsal_perfil or [(.24, 0), (.3, .45), (.55, .35), (.72, .55), (.86, .4), (.9, 0)]), cn)
    anal(c, conv(anal_perfil or [(.6, 0), (.66, .5), (.82, .4), (.86, 0)]), cn)
    cc, ca = cauda_comp or comp * 0.24, cauda_alt or alt * 0.85
    if cauda_borda:   # caudal de borda colorida: cauda cheia na cor da borda e outra menor por cima
        cauda(c, cauda_tipo, cc, ca, cauda_borda, esp=0.02)
        cauda(c, cauda_tipo, cc * 0.86, ca * 0.9, cn, esp=0.035)
    else:
        cauda(c, cauda_tipo, cc, ca, cn)
    peitoral(c, y0 + comp * 0.27, comp * 0.18, alt * 0.45, peitoral_cor or cn)
    pelvica(c, y0 + comp * 0.3, comp * 0.15, alt * 0.35, cn)
    olhos(c, y0 + comp * 0.11, olho, ang=32, iris=iris)
    if boca_cor:
        boca(c, larg * 0.5, alt * 0.08, boca_cor)
    return c


def papagaio(comp, alt, larg, cor, ventre=None, dorso=None, cor_nadadeira=None, bico='bege', cauda_tipo='lunada',
              olho=0.035, iris='laranja', cauda_cor=None):
    """Peixe-papagaio / bodião: cabeça rombuda com bico de dentes fundidos, dorsal e anal longas e baixas,
    peitorais altas e cauda em meia-lua ou truncada. Devolve o Corpo."""
    c = peixe_perca(comp, alt, larg, cor, ventre=ventre, dorso=dorso, forma='papagaio', cauda_tipo=cauda_tipo,
                    cauda_comp=comp * 0.25, cauda_alt=alt * 0.95, cor_nadadeira=cor_nadadeira, olho=olho, iris=iris,
                    dorsal_perfil=[(.26, 0), (.3, .3), (.85, .3), (.9, 0)],
                    anal_perfil=[(.64, 0), (.67, .3), (.86, .3), (.89, 0)])
    if cauda_cor:
        cauda(c, cauda_tipo, comp * 0.25, alt * 0.95, cauda_cor, esp=0.035)
    zc, rx, rz = c.em(c.y0)
    L.cano((0, c.y0 + 0.08, zc - rz * 0.2), (0, c.y0 - 0.05, zc - rz * 0.3), rz * 0.75, bico, lados=6, r2=rz * 0.45)
    return c


def brycon_detalhes(c, faixa='preto', adiposa='cinza'):
    """Detalhes dos Brycon (piracanjuba, pirapitingas, piabanha) num corpo de comprimento 2: adiposa, faixa
    escura no meio da cauda e boca."""
    y0 = c.y0
    dorsal(c, [(y0 + 1.58, 0), (y0 + 1.62, 0.09), (y0 + 1.72, 0.07), (y0 + 1.74, 0)], adiposa)
    zc, rx, rz = c.em(c.y1)
    if faixa:
        L.lamina([(c.y1 - 0.05, zc - 0.05), (c.y1 + 0.2, zc - 0.03), (c.y1 + 0.2, zc + 0.03),
                  (c.y1 - 0.05, zc + 0.05)], 0.035, faixa)
    boca(c, 0.06, 0.03, 'grafite', dz=-0.1)


def bagre(comp, alt, larg, cor, ventre=None, cauda_tipo='forcada', cor_nadadeira=None, barb_comp=0.35,
          barb_cor=None, olho=0.025, adiposa=True, forma='bagre', base_plana=False, lados=8, dorsal_alt=0.7,
          barb_queixo=True):
    """Bagre: cabeça larga e achatada, barbilhões, dorsal curta com espinho, adiposa, peitorais com espinho e
    cauda forcada. Devolve o Corpo."""
    cn = cor_nadadeira or cor
    c = corpo(perfil(comp, alt, larg, forma, base_plana=base_plana), cor, ventre=ventre, lados=lados)
    y0 = c.y0
    dorsal(c, [(y0 + comp * .3, 0), (y0 + comp * .32, alt * dorsal_alt), (y0 + comp * .42, alt * .3),
               (y0 + comp * .44, 0)], cn)
    if adiposa:
        dorsal(c, [(y0 + comp * .7, 0), (y0 + comp * .76, alt * .22), (y0 + comp * .86, alt * .18),
                   (y0 + comp * .88, 0)], cn)
    anal(c, [(y0 + comp * .66, 0), (y0 + comp * .7, alt * .4), (y0 + comp * .86, alt * .3), (y0 + comp * .88, 0)],
         cn)
    cauda(c, cauda_tipo, comp * 0.24, alt * 0.9, cn)
    peitoral(c, y0 + comp * 0.17, comp * 0.18, alt * 0.35, cn, abre=40, dz=-0.55, forma='longa')
    pelvica(c, y0 + comp * 0.48, comp * 0.12, alt * 0.3, cn)
    if olho:
        olhos(c, y0 + comp * 0.09, olho, ang=55)
    # barbilhões: maxilares longos para trás e dois pares no queixo
    zc, rx, rz = c.em(y0 + 0.01)
    bc = barb_cor or cn
    pares = [((rx * 0.8, y0 + 0.01, zc), (rx + barb_comp * 0.6, y0 + barb_comp * 0.7, zc - alt * 0.25))]
    if barb_queixo:
        pares += [((rx * 0.4, y0 + 0.02, zc - rz * 0.8), (rx * 0.6 + barb_comp * 0.2, y0 + barb_comp * 0.35,
                                                          zc - rz - alt * 0.35)),
                  ((rx * 0.15, y0 + 0.03, zc - rz * 0.9), (rx * 0.3, y0 + barb_comp * 0.3, zc - rz - alt * 0.45))]
    barbilhoes(pares, bc, r=alt * 0.03)
    return c


def cascudo(comp, alt, larg, cor, cor_nadadeira=None, dorsal_alt=1.1, dorsal_comp=0.28, cauda_tipo='truncada',
            olho=0.03, boca_cor=None, lados=8, iris=None):
    """Cascudo (Loricariidae): corpo achatado de ventre reto e cabeça larga, olhos no alto, grande dorsal em
    vela, peitorais e pélvicas em leque com espinho, boca em ventosa por baixo. Devolve o Corpo."""
    cn = cor_nadadeira or cor
    c = corpo(perfil(comp, alt, larg, 'cascudo', base_plana=True), cor, lados=lados)
    y0 = c.y0
    ya, yb = y0 + comp * .3, y0 + comp * (.3 + dorsal_comp)
    dorsal(c, [(ya, 0), (ya + 0.01, alt * dorsal_alt), (yb, alt * dorsal_alt * 0.55), (yb + comp * .04, 0)], cn)
    dorsal(c, [(y0 + comp * .8, 0), (y0 + comp * .82, alt * .25), (y0 + comp * .88, 0)], cn)
    cauda(c, cauda_tipo, comp * 0.24, alt * 1.0, cn)
    # peitorais e pélvicas em leque, quase horizontais, saindo dos flancos baixos
    for yy, a, ab in ((y0 + comp * .2, comp * .26, 12), (y0 + comp * .5, comp * .2, 15)):
        zc, rx, rz = c.em(yy)
        pf = [(0, -a * 0.12), (0.4 * a, -a * 0.35), (a, -a * 0.28), (a * 0.95, a * 0.05), (0.1 * a, a * 0.1)]
        for s in (1, -1):
            ob = L.lamina(pf, alt * 0.04, cn)
            girar(ob, (0, -80 * s, 0))      # contorno deitado: v negativo vira para fora (±X)
            girar(ob, (0, 0, -ab * s))
            ob.data.transform(Matrix.Translation((s * rx * 0.75, yy, zc - rz * 0.75)))
    # espinho da peitoral
    zc, rx, rz = c.em(y0 + comp * .2)
    L.par(L.cano, (rx * 0.8, y0 + comp * .2, zc - rz * 0.7), (rx + comp * .2, y0 + comp * .38, zc - rz * 0.85),
          alt * 0.05, cn, lados=3, r2=alt * 0.015)
    olhos(c, y0 + comp * 0.12, olho, ang=62, iris=iris)
    # ventosa sob a cabeça
    zc, rx, rz = c.em(y0 + comp * .06)
    L.cilindro(larg * 0.42, alt * 0.06, (0, y0 + comp * .07, zc - rz - alt * 0.02), boca_cor or cn, lados=8)
    return c


def peixe_bico(comp, alt, larg, cor, ventre, bico, cor_nadadeira, dorsal_perfil, olho=0.03, lados=8):
    """Marlins e agulhões: corpo fusiforme, bico (rostro) longo, dorsal alta na frente, peitorais longas e
    cauda lunada grande. Devolve o Corpo."""
    c = corpo(perfil(comp, alt, larg, 'fusiforme'), cor, ventre=ventre, lados=lados, faixa_ventre=0.35)
    y0 = c.y0
    zc, rx, rz = c.em(y0)
    L.cano((0, y0 + 0.02, zc - rz * 0.1), (0, y0 - bico, zc - alt * 0.08), alt * 0.09, cor, lados=4, r2=0)
    dorsal(c, [(y0 + comp * t, h * alt) for t, h in dorsal_perfil], cor_nadadeira)
    anal(c, [(y0 + comp * .62, 0), (y0 + comp * .64, alt * .55), (y0 + comp * .74, alt * .1), (y0 + comp * .76, 0)],
         cor_nadadeira)
    cauda(c, 'lunada', comp * 0.28, alt * 1.6, cor_nadadeira)
    peitoral(c, y0 + comp * 0.2, comp * 0.3, alt * 0.35, cor_nadadeira, abre=30, dz=-0.35, forma='longa')
    olhos(c, y0 + comp * 0.07, olho, ang=25)
    # quilhas do pedúnculo
    zc, rx, rz = c.em(c.y1)
    L.par(L.mancha, (rx * 1.3, c.y1 - comp * 0.03, zc), (rx * 0.6, comp * 0.05, rz * 0.4), cor)
    return c


def peixe_pequeno(comp, alt, larg, cor, ventre=None, cauda_tipo='arredondada', cor_nadadeira=None,
                  dorsal_t=(.58, .82), anal_t=(.52, .84), dorsal_h=.8, anal_h=.8, olho=None, iris=None,
                  forma='alongado', lados=8):
    """Peixes pequenos alongados (peixes anuais, rívulos, góbios, blênios): dorsal e anal recuadas e cauda
    grande. Devolve o Corpo."""
    cn = cor_nadadeira or cor
    c = corpo(perfil(comp, alt, larg, forma), cor, ventre=ventre, lados=lados)
    y0 = c.y0
    da, db = dorsal_t
    dorsal(c, [(y0 + comp * da, 0), (y0 + comp * (da + .03), alt * dorsal_h),
               (y0 + comp * db, alt * dorsal_h * 0.7), (y0 + comp * (db + .03), 0)], cn)
    aa, ab = anal_t
    anal(c, [(y0 + comp * aa, 0), (y0 + comp * (aa + .03), alt * anal_h), (y0 + comp * ab, alt * anal_h * 0.7),
             (y0 + comp * (ab + .03), 0)], cn)
    cauda(c, cauda_tipo, comp * 0.26, alt * 1.15, cn)
    peitoral(c, y0 + comp * 0.2, comp * 0.15, alt * 0.5, cn, abre=30)
    pelvica(c, y0 + comp * 0.4, comp * 0.1, alt * 0.3, cn)
    olhos(c, y0 + comp * 0.09, olho or alt * 0.2, ang=35, iris=iris)
    return c


def _tubo_descendo(pontos, raios, cor, lados=6):
    """L.tubo para um caminho que DESCE (z decrescente): monta deitado e gira 90° em X, para a seção não
    torcer onde o caminho fica vertical. raios (rx, rz) com rz = profundidade frente-trás."""
    construir = [(x, z, -y) for x, y, z in pontos]
    ob = L.tubo(construir, raios, cor, lados=lados)
    ob.data.transform(L._rotacao((90, 0, 0)))
    return ob


def cavalo_marinho(cor, cor_detalhe, focinho=0.28, olho=0.035, iris=None, cor_ventre=None):
    """Cavalo-marinho em pé (nadando ereto): cabeça em ângulo reto com focinho tubular para -Y, coroa,
    tronco com barriga saliente, cauda que afina e enrola para a frente. Devolve dict com pontos úteis."""
    # tronco e cauda (descendo): do pescoço até a ponta de baixo da cauda
    tronco = [(0, 0.05, 1.62), (0, -0.02, 1.5), (0, -0.08, 1.3), (0, -0.06, 1.05), (0, 0.02, 0.85),
              (0, 0.06, 0.65), (0, 0.06, 0.45), (0, 0.02, 0.3), (0, -0.04, 0.2)]
    raios = [(0.07, 0.09), (0.09, 0.13), (0.11, 0.17), (0.11, 0.17), (0.09, 0.13), (0.06, 0.08), (0.045, 0.05),
             (0.035, 0.035), (0.028, 0.028)]
    _tubo_descendo(tronco, raios, cor, lados=6)
    if cor_ventre:
        _tubo_descendo([(0, y - 0.05, z) for x, y, z in tronco[1:5]],
                       [(rx * 0.85, rz * 0.9) for rx, rz in raios[1:5]], cor_ventre, lados=6)
    # ponta da cauda enrolando para a frente e para cima
    L.tubo([(0, -0.02, 0.21), (0, -0.1, 0.17), (0, -0.16, 0.22), (0, -0.15, 0.3)], [0.028, 0.024, 0.02, 0.0],
           cor, lados=5)
    # cabeça e focinho (horizontal, para -Y)
    L.tubo([(0, 0.1, 1.68), (0, 0.0, 1.66), (0, -0.1, 1.6), (0, -0.1 - focinho, 1.58)],
           [(0.07, 0.08), (0.08, 0.1), (0.035, 0.04), (0.03, 0.035)], cor, lados=6)
    L.cone(0.04, 0.09, (0, 0.04, 1.72), cor_detalhe, lados=4, rot=(-10, 0, 0))     # coroa
    olhos_p = (0.075, -0.02, 1.68)
    if iris:
        L.par(L.mancha, olhos_p, (olho * 1.6, olho * 1.6, olho * 0.5), iris, rot=(0, 90, 0))
    L.olhos(olhos_p, olho)
    # dorsal nas costas e peitoral atrás da cabeça
    L.lamina([(0.08, 0.98), (0.2, 1.02), (0.22, 1.18), (0.12, 1.24)], 0.015, cor_detalhe)
    L.par(L.lamina, [(0, 0), (0.06, -0.04), (0.08, 0.05), (0.02, 0.06)], 0.01, cor_detalhe,
          pos=(0.07, 0.04, 1.5), rot=(0, 0, -30))
    return {'tronco': tronco, 'raios': raios}


def cavalo_pintas(info, n, tam, cores, seed=1, zmin=0.6, zmax=1.55, ang=(-80, 80)):
    """Pintas na pele do tronco do cavalo-marinho (dos dois lados), alternando as `cores`."""
    rnd = random.Random(seed)
    tr, rs = info['tronco'], info['raios']
    for i in range(n):
        z = rnd.uniform(zmin, zmax)
        k = next(j for j in range(len(tr) - 1) if tr[j + 1][2] <= z <= tr[j][2])
        f = (tr[k][2] - z) / (tr[k][2] - tr[k + 1][2])
        yc = tr[k][1] + (tr[k + 1][1] - tr[k][1]) * f
        rx = rs[k][0] + (rs[k + 1][0] - rs[k][0]) * f
        rz = rs[k][1] + (rs[k + 1][1] - rs[k][1]) * f
        a = rnd.uniform(*ang)
        if i % 2:
            a = 180 - a
        ar = math.radians(a)
        pos = (rx * math.cos(ar), yc - rz * math.sin(ar), z)
        L.mancha(pos, (tam, tam, tam * 0.4), cores[i % len(cores)], rot=(0, 90, -a))
