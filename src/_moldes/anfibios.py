"""
Moldes dos anfíbios do kit (sapinhos, pererecas, rãs e a salamandra). Uso nos scripts de espécie:

    from _moldes import anfibios as M
    A = M.sapo('anfibios_verde_vivo', 'anfibios_vermelho', maos='anfibios_vermelho', granulos=...)
    M.faixa(A, 25, -0.3, 0.3, 'creme_ventre')          # linha dorsolateral dos dois lados
    M.pintas(A, 18, 'amarelo_ouro', semente=3)          # manchas espalhadas no dorso

Pose dos anuros: sentado sobre z = 0, cabeça para -Y, coxas dobradas ao lado do corpo, pés e mãos espalmados no
chão. `sapo` devolve um dicionário com o perfil do corpo (para pôr manchas, faixas e grânulos na pele), a posição
dos olhos, dos joelhos e das mãos. `salamandra` monta a salamandra andando, de corpo comprido e cauda longa.
"""
import math
import random

import lib as L

L.PALETA.update({
    'anfibios_iris': '#c08a2e',            # íris bronze da maioria das rãs
    'anfibios_vermelho': '#d8262a',        # barriga, palmas e plantas dos Melanophryniscus
    'anfibios_verde_vivo': '#74bf2a',      # sapinho-admirável
    'anfibios_verde_oliva': '#56793a',     # sapinho-verde-de-barriga-vermelha
    'anfibios_amarelo_pinta': '#ecd83a',   # pintas amarelas do sapinho-admirável
    'anfibios_abobora': '#f2961c',         # Brachycephalus
    'anfibios_castanho': '#7a4a2a',        # dorso castanho de rãzinhas
    'anfibios_castanho_claro': '#a8784a',
    'anfibios_pardo_claro': '#b89a6e',
    'anfibios_bege_perereca': '#ad987c',   # pererecas pálidas (Ololygon)
    'anfibios_cinza_pardo': '#7f7266',     # Holoaden, Proceratophrys
    'anfibios_roxo_pardo': '#5e4652',      # Chiasmocleis
    'anfibios_laranja_perereca': '#d9803a',  # Bokermannohyla, Xenohyla
    'anfibios_ocre': '#c8913a',
    'anfibios_marrom_noite': '#33261f',    # faixas laterais escuras
    'anfibios_creme_amarelado': '#ead9a0',
})


def _lerp(a, b, t):
    return a + (b - a) * t


def perfil(A, y):
    """(cz, rx, rz) do corpo interpolados na posição y (presa às pontas)."""
    P = A['perfil']
    if y <= P[0][0]:
        return P[0][1:]
    for (y0, *a), (y1, *b) in zip(P, P[1:]):
        if y <= y1:
            t = (y - y0) / (y1 - y0)
            return tuple(_lerp(u, v, t) for u, v in zip(a, b))
    return P[-1][1:]


def pele(A, ang, y, fora=0.0):
    """Ponto na pele do corpo (ang em graus: 0 = lado +X, 90 = dorso, 180 = lado −X) → (pos, rot) de uma mancha."""
    cz, rx, rz = perfil(A, y)
    a = math.radians(ang)
    k = 0.97 + fora
    return (rx * k * math.cos(a), y, cz + rz * k * math.sin(a)), (0, 90 - ang, 0)


def _toes(base, direcao, n, comp, larg, cor, abertura, disco=None, r_disco=0.0):
    """Dedos em leque (manchas compridas) saindo de `base` na direção (dx, dy)."""
    a0 = math.atan2(direcao[0], direcao[1])
    for i in range(n):
        a = a0 + math.radians(abertura) * ((i / (n - 1)) - 0.5) if n > 1 else a0
        dx, dy = math.sin(a), math.cos(a)
        c = (base[0] + dx * comp * 0.5, base[1] + dy * comp * 0.5, base[2])
        L.mancha(c, (larg, comp * 0.5, larg * 0.5), cor, rot=(0, 0, math.degrees(math.atan2(-dx, dy))))
        if disco:
            L.mancha((base[0] + dx * comp, base[1] + dy * comp, base[2] + 0.003),
                     (r_disco, r_disco, r_disco * 0.5), disco)


def sapo(dorso, ventre, membros=None, maos=None, coxa=None, iris='anfibios_iris', focinho_cor=None,
         larg=1.0, alt=1.0, cab=1.0, focinho=0.0, pernas=1.0, bracos=1.0, grossura=1.0,
         postura=0.0, olho=1.0, discos=None, r_disco=0.022, dedos=0.09, lados=8):
    """
    Anuro sentado. Cores: dorso, ventre (barriga e garganta, aparece embaixo dos flancos), membros (padrão = dorso),
    maos (dedos das mãos e dos pés; padrão = membros), coxa (coxa e canela; padrão = membros), iris ('olho' = olho
    todo preto, sem pupila). Forma: larg/alt do tronco, cab (tamanho da cabeça), focinho (alonga o focinho),
    pernas/bracos (comprimento), grossura (membros), postura (0 agachado, 1 erguido como perereca), olho (tamanho),
    discos (cor dos discos adesivos nas pontas dos dedos das pererecas; None = sem discos).
    """
    membros = membros or dorso
    maos = maos or membros
    coxa = coxa or membros
    zlev = lambda y: postura * 0.2 * (0.42 - y)   # noqa: E731  ergue a frente
    P = [
        (-0.50 - focinho, 0.14, 0.065 * cab, 0.035 * cab),
        (-0.41 - focinho * 0.5, 0.17, 0.165 * cab * (larg ** 0.5), 0.085 * cab),
        (-0.24, 0.205, 0.215 * cab * (larg ** 0.5), 0.12 * cab),
        (-0.02, 0.215, 0.25 * larg, 0.15 * alt),
        (0.22, 0.185, 0.23 * larg, 0.135 * alt),
        (0.40, 0.12, 0.1 * larg, 0.07 * alt),
    ]
    P = [(y, z + zlev(y), rx, rz) for y, z, rx, rz in P]
    A = {'perfil': P, 'zlev': zlev}
    L.tubo([(0, y, z) for y, z, _, _ in P], [(rx, rz) for _, _, rx, rz in P], dorso, lados=lados)
    # ventre: aparece por baixo dos flancos e na garganta
    V = [(-0.40 - focinho * 0.5, 0.0), (-0.24, 0.0), (0.0, 0.0), (0.3, 0.0)]
    pts, rs = [], []
    for y, _ in V:
        cz, rx, rz = perfil(A, y)
        pts.append((0, y, cz - rz * 0.42))
        rs.append((rx * 0.88, rz * 0.55))
    L.tubo(pts, rs, ventre, lados=5)
    # olhos salientes no alto da cabeça
    ye = -0.33 - focinho * 0.3
    cz, rx, rz = perfil(A, ye)
    r = 0.062 * olho * cab
    pe = (rx * 0.62, ye, cz + rz * 0.72)
    L.par(L.esfera, r, pe, iris)
    if iris != 'olho':
        L.par(L.mancha, (pe[0] + r * 0.86, ye - r * 0.3, pe[2] + r * 0.05), (r * 0.16, r * 0.5, r * 0.32), 'olho',
              rot=(0, 0, -25))
    A['olho'] = pe
    A['r_olho'] = r
    # pernas de trás dobradas (lado +X, espelhadas)
    g = grossura
    zq = perfil(A, 0.28)[0] - 0.02
    quadril = (0.12 * larg, 0.28, zq)
    joelho = (0.27 * larg + 0.05 * pernas, 0.28 - 0.31 * pernas, 0.09 + postura * 0.04)
    calcanhar = (0.19 * larg + 0.03 * pernas, joelho[1] + 0.33 * pernas, 0.045)
    ponta = (calcanhar[0] + 0.13 * pernas, calcanhar[1] - 0.3 * pernas, 0.018)
    L.par(L.tubo, [quadril, joelho], [(0.085 * g, 0.075 * g), (0.055 * g, 0.05 * g)], coxa, lados=5)
    L.par(L.tubo, [joelho, calcanhar], [(0.045 * g, 0.04 * g), (0.035 * g, 0.03 * g)], coxa, lados=5)
    L.par(L.tubo, [calcanhar, ponta], [(0.03 * g, 0.02), (0.035 * g, 0.012)], membros, lados=4)
    dpe = (ponta[0] - calcanhar[0], ponta[1] - calcanhar[1])
    n = math.hypot(*dpe)
    for sx in (1, -1):
        _toes((ponta[0] * sx, ponta[1], 0.012), (dpe[0] / n * sx, dpe[1] / n), 3, dedos * pernas,
              0.017 * g, maos, 60, discos, r_disco)
    # braços: ombro → cotovelo → pulso
    zo = perfil(A, -0.17)[0] - 0.05
    ombro = (0.12 * larg, -0.17, zo)
    cotovelo = (0.21 * larg, -0.14 + 0.02 * postura, max(0.06, zo * 0.5))
    pulso = (0.18 * larg + 0.02 * bracos, -0.27 - 0.05 * bracos - 0.04 * postura, 0.02)
    L.par(L.tubo, [ombro, cotovelo, pulso], [0.04 * g, 0.034 * g, 0.026 * g], membros, lados=4)
    for sx in (1, -1):
        _toes((pulso[0] * sx, pulso[1], 0.01), (0.35 * sx, -0.94), 3, dedos * 0.8 * bracos, 0.015 * g, maos, 70,
              discos, r_disco * 0.85)
    A.update(joelho=joelho, calcanhar=calcanhar, pulso=pulso, ombro=ombro, quadril=quadril, ponta_pe=ponta)
    if focinho_cor:
        L.esfera(0.035 * cab, (0, P[0][0] + 0.02, P[0][1]), focinho_cor, escala=(1.2, 1, 0.8))
    return A


def faixa(A, ang, y0, y1, cor, larg=0.025, n=4, ambos=True, fora=0.0, espessura=0.01):
    """Faixa colada à pele no ângulo `ang` (0 = flanco, 90 = linha dorsal), de y0 a y1; `ambos` espelha no outro lado."""
    angs = (ang, 180 - ang) if (ambos and abs(ang - 90) > 1) else (ang,)
    for a in angs:
        s, c = abs(math.sin(math.radians(a))), abs(math.cos(math.radians(a)))
        pts, rs = [], []
        for i in range(n):
            y = _lerp(y0, y1, i / (n - 1))
            cz, rx, rz = perfil(A, y)
            k = 0.99 + fora
            pts.append((rx * k * math.cos(math.radians(a)), y, cz + rz * k * math.sin(math.radians(a))))
            f = 0.55 if i in (0, n - 1) else 1.0
            rs.append(((larg * s + espessura * c) * f, (larg * c + espessura * s) * f))
        L.tubo(pts, rs, cor, lados=4)


def pintas(A, n, cor, semente=1, tam=(0.03, 0.035), y=(-0.3, 0.32), ang=(15, 165), alto=0.012, fora=0.0):
    """`n` manchas espalhadas na pele (dorso e flancos)."""
    rnd = random.Random(semente)
    for _ in range(n):
        yy = rnd.uniform(*y)
        pos, rot = pele(A, rnd.uniform(*ang), yy, fora)
        s = rnd.uniform(0.75, 1.2)
        L.mancha(pos, (tam[0] * s, tam[1] * s, alto), cor, rot=rot)


def granulos(A, n, cor, semente=1, tam=0.02, y=(-0.25, 0.34), ang=(10, 170)):
    """Verrugas/grânulos salientes (manchas altas) na pele dos sapos."""
    pintas(A, n, cor, semente, tam=(tam, tam), y=y, ang=ang, alto=tam * 0.8, fora=0.01)


def manchas_membros(A, cor, tam=0.022, n_coxa=2):
    """Barras escuras atravessadas nas coxas e canelas (padrão comum das rãs)."""
    q, j, c = A['quadril'], A['joelho'], A['calcanhar']
    for sx in (1, -1):
        for (a, b) in ((q, j), (j, c)):
            for i in range(n_coxa):
                t = (i + 1) / (n_coxa + 1)
                p = (sx * _lerp(a[0], b[0], t), _lerp(a[1], b[1], t), _lerp(a[2], b[2], t) + 0.04)
                ang = math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) * sx
                L.mancha(p, (tam * 1.6, tam * 0.6, tam * 0.5), cor, rot=(0, 0, -ang))


def salamandra(dorso, flanco, ventre, pintas_cor=None, semente=1, lados=7):
    """
    Salamandra andando: cabeça larga e achatada (−Y), tronco cilíndrico, quatro patinhas curtas abertas com mãos
    espalmadas e cauda longa afinando em leve curva. dorso = faixa larga no alto do corpo; flanco = resto do corpo;
    pintas_cor = salpicos claros nos flancos e na cauda.
    """
    caminho = [(0.0, -0.52), (0.0, -0.46), (0.005, -0.36), (0.015, -0.22), (0.02, -0.05), (0.01, 0.08),
               (-0.02, 0.22), (-0.045, 0.36), (-0.04, 0.48), (0.0, 0.57)]
    raios = [(0.02, 0.014), (0.055, 0.03), (0.06, 0.036), (0.058, 0.045), (0.06, 0.047), (0.055, 0.044),
             (0.042, 0.04), (0.03, 0.03), (0.018, 0.018), (0.0, 0.0)]
    z0 = 0.05
    pts = [(x, y, z0 + (0.006 if i in (1, 2) else 0)) for i, (x, y) in enumerate(caminho)]
    L.tubo(pts, raios, flanco, lados=lados)
    # faixa dorsal clara (achatada, no alto do corpo e da cauda)
    dpts = [(x, y, z0 + rz * 0.72) for (x, y, _), (_, rz) in zip(pts[1:-1], raios[1:-1])]
    drs = [(rx * 0.72, rz * 0.4) for rx, rz in raios[1:-1]]
    L.tubo(dpts, drs, dorso, lados=6)
    # ventre
    L.tubo([(x, y, z0 - rz * 0.45) for (x, y, _), (_, rz) in zip(pts[1:7], raios[1:7])],
           [(rx * 0.8, rz * 0.5) for rx, rz in raios[1:7]], ventre, lados=6)
    # olhos salientes
    L.par(L.esfera, 0.022, (0.04, -0.42, z0 + 0.03), 'olho')
    # patas: ombro (y −0.26) e quadril (y 0.07) → cotovelo para fora → mão espalmada no chão
    for y, dy in ((-0.26, -0.05), (0.07, 0.04)):
        for sx in (1, -1):
            o = (sx * 0.045, y, z0 - 0.005)
            c = (sx * 0.11, y + dy * 0.4, 0.045)
            m = (sx * 0.13, y + dy, 0.01)
            L.tubo([o, c, m], [0.03, 0.024, 0.018], flanco, lados=4)
            L.mancha((sx * 0.14, y + dy * 1.4, 0.006), (0.036, 0.03, 0.008), flanco,
                     rot=(0, 0, sx * 25))
    if pintas_cor:
        rnd = random.Random(semente)
        for _ in range(16):
            i = rnd.randint(2, 7)
            t = rnd.random()
            (xa, ya, za), (xb, yb, zb) = pts[i], pts[i + 1]
            (ra, rza), (rb, rzb) = raios[i], raios[i + 1]
            x, y = _lerp(xa, xb, t), _lerp(ya, yb, t)
            rx, rz = _lerp(ra, rb, t), _lerp(rza, rzb, t)
            ang = rnd.choice((rnd.uniform(-20, 35), rnd.uniform(145, 200)))
            a = math.radians(ang)
            L.mancha((x + rx * 0.98 * math.cos(a), y, z0 + rz * 0.98 * math.sin(a)), (0.008, 0.01, 0.004),
                     pintas_cor, rot=(0, 90 - ang, 0))
    return {'z0': z0, 'caminho': pts, 'raios': raios}
