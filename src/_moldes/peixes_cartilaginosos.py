"""
Moldes do lote de peixes cartilaginosos: tubarões (corpo fusiforme, martelo), raias (disco losangular, redondo,
asa de manta ou de raia-águia), violas, cação-anjo, peixe-serra e raia-elétrica.

    from _moldes import peixes_cartilaginosos as M

Coordenadas dos tubarões: focinho em y = -1, cauda para +Y, eixo do corpo em z = 0 (a lib normaliza tudo na
exportação). Discos de raia: contorno da metade +X em (x, y), do focinho (x = 0) até a traseira (x = 0).
"""
import math
import random

import bmesh

import lib as L

P = 'peixes_cartilaginosos_'
L.PALETA.update({
    P + 'cinza': '#7d8a96',          # dorso cinza dos tubarões-galha e dos martelos
    P + 'cinza_escuro': '#525d69',
    P + 'bronze': '#8d8371',         # cinza-bronzeado (corre-costa, faqueta, galha-branca)
    P + 'ardosia': '#646f7a',        # tubarão-branco
    P + 'ventre': '#f0eee6',
    P + 'limao': '#bba96a',          # tubarão-limão
    P + 'lixa': '#a07b4f',           # tubarão-lixa
    P + 'baleia': '#3d5870',         # tubarão-baleia
    P + 'frade': '#5e5a56',          # tubarão-frade
    P + 'raposo': '#5c5f7c',         # cinza-arroxeado dos tubarões-raposa
    P + 'areia': '#c4a880',          # violas e cação-anjo
    P + 'pardo': '#8a6b4b',
    P + 'pardo_escuro': '#5b4433',
    P + 'ferrugem': '#9c5b3d',       # raia-santa
    P + 'oliva': '#7f7752',          # raias-sapo e manta-chilena
    P + 'manta': '#24272d',          # dorso preto das mantas
    P + 'dourado': '#c99f4c',        # cambeva
    P + 'fenda': '#2f343a',          # fendas branquiais, boca
    P + 'pinta': '#ece6d2',          # pintas claras
    P + 'ponta_escura': '#3a3f46',   # pontas escuras das nadadeiras
    P + 'olho_verde': '#3f8a52',     # cação-noturno
    P + 'cinza_pardo': '#857a6c',    # raia-de-colares
})


def c(nome):
    """Cor do lote ('cinza' → 'peixes_cartilaginosos_cinza') ou da paleta geral."""
    return P + nome if (P + nome) in L.PALETA else nome


def pintar_ventre(ob, cor, limiar=-0.35):
    """Pinta com `cor` as faces de `ob` voltadas para baixo (normal z < limiar): contrassombreamento."""
    me = ob.data
    me.materials.append(L.material(c(cor)))
    i = len(me.materials) - 1
    for p in me.polygons:
        if p.normal.z < limiar:
            p.material_index = i


def cortar(pts, f):
    """Recorta o polígono 2D `pts` mantendo a parte onde f(p) >= 0 (f linear): pontas coloridas de nadadeira."""
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        fa, fb = f(a), f(b)
        if fa >= 0:
            out.append(a)
        if (fa >= 0) != (fb >= 0):
            t = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


# --- corpo fusiforme -------------------------------------------------------------------------------------

class Corpo:
    """Estações (y, z, rx, rz) do corpo, para encaixar nadadeiras, olhos e fendas na superfície."""

    def __init__(self, est):
        self.est = sorted(est)

    def em(self, y):
        e = self.est
        if y <= e[0][0]:
            return e[0][1:]
        for a, b in zip(e, e[1:]):
            if y <= b[0]:
                t = (y - a[0]) / (b[0] - a[0])
                return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
        return e[-1][1:]

    def sup(self, y, ang, fator=1.0):
        """(pos, rot) na pele em y, no ângulo `ang` (0 = lado +X, 90 = dorso)."""
        z, rx, rz = self.em(y)
        return L.na_superficie((0, z), (rx * fator, rz * fator), ang, y)


def estacoes(alt=0.15, larg=0.13, focinho=0.22, ponta=0.0, ped=0.62, r_ped=0.035, z_focinho=0.0,
             perfil=(0.55, 0.85, 1.0, 0.95, 0.55)):
    """Estações padrão de um tubarão: focinho em y=-1 (ponta 0 = bico), pedúnculo da cauda em `ped`."""
    ys = [-1.0, -1 + focinho * 0.4, -1 + focinho, -0.5, -0.05, 0.3, ped]
    f = [ponta] + list(perfil)
    est = []
    for i, y in enumerate(ys[:-1]):
        z = z_focinho * (1 - i / 2) if i < 2 else 0.0
        est.append((y, z, larg * f[i], alt * f[i]))
    est.append((ped, 0.0, r_ped * 0.75, r_ped))
    return est


def corpo(est, cor, ventre='ventre', lados=8, limiar=-0.35):
    """Corpo (loft) pelas estações; ventre claro nas faces de baixo. Devolve Corpo."""
    ob = L.tubo([(0, y, z) for y, z, rx, rz in est], [(rx, rz) for y, z, rx, rz in est], c(cor), lados=lados)
    if ventre:
        pintar_ventre(ob, ventre, limiar)
    return Corpo(est)


def nadadeira(cp, y, base, alt, cor, recuo=None, esp=0.02, baixo=False, ponta=None, f_ponta=0.3, x=0.0,
              arred=False, rot=(0, 0, 0), afundar=0.8):
    """Nadadeira vertical (dorsal, anal) presa ao corpo em y; `recuo` = quanto a ponta vai para trás;
    `ponta` = cor da ponta (fração f_ponta da altura); arred = ponta arredondada."""
    r = base * 0.5 if recuo is None else recuo
    if arred:
        topo = [(r - 0.04 * alt / 0.2, alt * 0.93), (r + 0.01, alt), (r + 0.06 * alt / 0.2, alt * 0.9)]
    else:
        topo = [(r, alt), (r + 0.02 + alt * 0.08, alt * 0.9)]
    pts = [(0, -0.04)] + topo + [(base * 0.75, alt * 0.2), (base + 0.03, 0.0), (base * 0.85, -0.04)]
    s = -1 if baixo else 1
    pts = [(u, s * v) for u, v in pts]
    z, rx, rz = cp.em(y + base * 0.4)
    pos = (x, y, z + s * rz * afundar)
    L.lamina(pts, esp, c(cor), pos=pos, rot=rot)
    if ponta:
        lim = alt * (1 - f_ponta)
        pp = cortar(pts, lambda p: s * p[1] - lim)
        if len(pp) >= 3:
            L.lamina(pp, esp * 1.6, c(ponta), pos=pos, rot=rot)
    return pts


def peitorais(cp, y, env, corda, cor, recuo=None, queda=20, esp=0.02, ponta=None, f_ponta=0.3, arred=False,
              xr=0.8, zr=-0.45, giro=0):
    """Par de nadadeiras horizontais (peitorais, pélvicas) com raiz em y; `queda` em graus para baixo;
    `giro` (graus) aponta a ponta para trás."""
    z, rx, rz = cp.em(y)
    r = corda * 0.8 if recuo is None else recuo
    if arred:
        pts = [(0, -corda * 0.5), (env * 0.7, -corda * 0.5 + r * 0.7), (env, -corda * 0.5 + r + corda * 0.1),
               (env * 0.85, -corda * 0.5 + r + corda * 0.45), (env * 0.3, corda * 0.4), (0, corda * 0.5)]
    else:
        pts = [(0, -corda * 0.5), (env, -corda * 0.5 + r), (env * 0.86, -corda * 0.5 + r + corda * 0.3),
               (env * 0.3, corda * 0.3), (0, corda * 0.5)]
    for s in (1, -1):
        pp = [(s * u, v) for u, v in pts]
        rot = (0, s * queda, s * giro)
        pos = (s * rx * xr, y, z + rz * zr)
        L.prisma(pp, esp, pos, c(cor), eixo='Z', rot=rot)
        if ponta:
            pc = cortar(pts, lambda p: p[0] - env * (1 - f_ponta))
            if len(pc) >= 3:
                L.prisma([(s * u, v) for u, v in pc], esp * 1.6, pos, c(ponta), eixo='Z', rot=rot)


def caudal(cp, y_ped, cor, sup=0.42, ang_sup=35, inf=0.2, ang_inf=55, larg=0.13, garfo=0.12, esp=0.02,
           ponta_inf=None, ponta_sup=None, f_ponta=0.4, entalhe=True):
    """Cauda heterocerca no pedúnculo: lobo superior (`sup`, `ang_sup`) e inferior (`inf`, `ang_inf`).
    Lobos iguais e abertos = cauda em meia-lua (tubarão-branco); sup enorme e baixo = tubarão-raposa."""
    z, rx, rz = cp.em(y_ped)
    a, b = math.radians(ang_sup), math.radians(ang_inf)
    d = (math.cos(a), math.sin(a))
    n = (math.sin(a), -math.cos(a))
    ts = (sup * d[0], sup * d[1])
    pts = [(-0.05, rz * 0.8), ts]
    if entalhe:
        pts.append((ts[0] - d[0] * sup * 0.12 + n[0] * larg * 0.5, ts[1] - d[1] * sup * 0.12 + n[1] * larg * 0.5))
    pts.append((ts[0] * 0.5 + n[0] * larg, ts[1] * 0.5 + n[1] * larg))
    pts.append((garfo, 0.0))
    if inf > 0:
        pts.append((inf * math.cos(b), -inf * math.sin(b)))
        pts.append((0.02, -rz * 0.9))
    else:
        pts.append((0.0, -rz * 0.6))
    pts = [(u, v) for u, v in pts]
    pos = (0, y_ped, z)
    L.lamina(pts, esp, c(cor), pos=pos)
    if ponta_inf and inf > 0:
        lim = inf * math.sin(b) * (1 - f_ponta)
        pp = cortar(pts, lambda p: -p[1] - lim)
        if len(pp) >= 3:
            L.lamina(pp, esp * 1.6, c(ponta_inf), pos=pos)
    if ponta_sup:
        lim = sup * (1 - f_ponta)
        pp = cortar(pts, lambda p: p[0] * d[0] + p[1] * d[1] - lim)
        if len(pp) >= 3:
            L.lamina(pp, esp * 1.6, c(ponta_sup), pos=pos)
    return pts


def fendas(cp, y0, n, dy, cor='fenda', alt=0.45, angs=(5,), larg=0.007):
    """Fendas branquiais: `n` traços verticais em cada flanco a partir de y0; `angs` = alturas (graus) dos
    pedaços de cada fenda (vários ângulos = fenda que contorna o corpo, como no tubarão-frade)."""
    for i in range(n):
        y = y0 + i * dy
        z, rx, rz = cp.em(y)
        for ang in angs:
            for a in (ang, 180 - ang):
                pos, rot = L.na_superficie((0, z), (rx * 1.01, rz * 1.01), a, y)
                L.mancha(pos, (rz * alt, larg, 0.012), c(cor), rot=rot)


def olhos(cp, y, r, ang=28, cor='olho'):
    pos, _ = cp.sup(y, ang)
    L.olhos(pos, r, cor=cor)


def pintas(cp, n, y0, y1, tam, cor, angs=(10, 170), semente=1, alongar=1.0):
    """Pintas espalhadas na pele entre y0 e y1, entre os ângulos angs (graus; 90 = dorso)."""
    rnd = random.Random(semente)
    for _ in range(n):
        y = rnd.uniform(y0, y1)
        pos, rot = cp.sup(y, rnd.uniform(*angs), 1.0)
        L.mancha(pos, (tam, tam * alongar, min(0.012, tam * 0.5)), c(cor), rot=rot)


def tubarao(cor, est=None, ventre='ventre', limiar=-0.35, lados=8,
            d1=None, d2=None, anal=None, pelvica=None, peitoral=None, cauda=None,
            olho=None, branquias=None, cor_nad=None):
    """
    Tubarão completo a partir de dicionários de parâmetros (None = padrão; False = sem a peça):
    d1/d2/anal → nadadeira(); pelvica/peitoral → peitorais(); cauda → caudal(); olho = (y, r[, ang]);
    branquias = (y0, n, dy[, alt]). Devolve o Corpo para o script acrescentar detalhes da espécie.
    """
    est = est or estacoes()
    cp = corpo(est, cor, ventre, lados, limiar)
    cn = cor_nad or cor
    ped = est[-1][0]

    def fin(par, padrao, fn):
        if par is False:
            return
        k = dict(padrao)
        k.update(par or {})
        k.setdefault('cor', cn)
        fn(cp, **k)

    fin(d1, dict(y=-0.32, base=0.3, alt=0.26), nadadeira)
    fin(d2, dict(y=0.3, base=0.1, alt=0.07, recuo=0.05), nadadeira)
    fin(anal, dict(y=0.36, base=0.09, alt=0.06, recuo=0.05, baixo=True), nadadeira)
    fin(pelvica, dict(y=0.12, env=0.11, corda=0.1, queda=30, xr=0.5, zr=-0.6), peitorais)
    fin(peitoral, dict(y=-0.55, env=0.34, corda=0.2, queda=22), peitorais)
    fin(cauda, dict(y_ped=ped - 0.02), caudal)
    if olho is not False:
        o = olho or (-0.82, 0.022)
        olhos(cp, o[0], o[1], *(o[2:] or ()))
    if branquias is not False:
        b = branquias or (-0.7, 5, 0.035)
        fendas(cp, b[0], b[1], b[2], alt=b[3] if len(b) > 3 else 0.45)
    return cp


# --- tubarões-martelo ------------------------------------------------------------------------------------

CEFALOFOLIOS = {
    # metade +X do cefalofólio em (x, y), da frente no meio (x=0) até a traseira no meio
    'recortado': [(0, -0.975), (0.04, -0.995), (0.08, -0.985), (0.12, -0.993), (0.18, -0.975), (0.24, -0.95),
                  (0.275, -0.925), (0.27, -0.895), (0.2, -0.9), (0.12, -0.885), (0.06, -0.86), (0, -0.84)],
    'liso': [(0, -1.0), (0.1, -0.99), (0.19, -0.965), (0.255, -0.93), (0.275, -0.9), (0.265, -0.875),
             (0.17, -0.885), (0.08, -0.87), (0, -0.84)],
    'reto': [(0, -0.985), (0.03, -0.995), (0.15, -0.993), (0.27, -0.985), (0.29, -0.96), (0.28, -0.935),
             (0.2, -0.94), (0.1, -0.925), (0.04, -0.89), (0, -0.87)],
    'pa': [(0, -1.0), (0.07, -0.99), (0.12, -0.955), (0.145, -0.9), (0.14, -0.86), (0.09, -0.85), (0, -0.83)],
    'malho': [(0, -0.975), (0.035, -0.99), (0.08, -0.985), (0.11, -0.99), (0.2, -0.975), (0.27, -0.95),
              (0.3, -0.915), (0.295, -0.86), (0.25, -0.875), (0.15, -0.885), (0.07, -0.86), (0, -0.83)],
    'arqueado': [(0, -0.985), (0.04, -1.0), (0.1, -0.99), (0.16, -0.965), (0.21, -0.925), (0.22, -0.885),
                 (0.17, -0.875), (0.09, -0.86), (0, -0.83)],
}


def cefalofolio(forma, cor, z=0.0, esp=0.05, ventre='ventre', r_olho=0.02):
    """Cabeça em martelo (prisma achatado) com os olhos nas pontas laterais."""
    meio = CEFALOFOLIOS[forma] if isinstance(forma, str) else forma
    full = meio + [(-x, y) for x, y in reversed(meio[1:-1])]
    ob = L.prisma(full, esp, (0, 0, z), c(cor), eixo='Z')
    if ventre:
        pintar_ventre(ob, ventre, -0.5)
    xm = max(meio, key=lambda p: p[0])
    L.olhos((xm[0] + 0.004, xm[1], z), r_olho)
    return meio


def est_martelo(alt=0.14, larg=0.12, ped=0.62):
    """Estações do corpo dos martelos: começa atrás do cefalofólio."""
    return [(-0.93, 0.0, larg * 0.32, alt * 0.22), (-0.8, 0.0, larg * 0.6, alt * 0.6), (-0.5, 0.0, larg, alt),
            (-0.05, 0.0, larg * 0.95, alt * 0.95), (0.3, 0.0, larg * 0.55, alt * 0.55), (ped, 0.0, 0.026, 0.035)]


# --- discos de raia --------------------------------------------------------------------------------------

class Disco:
    def __init__(self, full, centro, z, alt, anel, curva):
        self.full, self.centro, self.z, self.alt, self.anel, self.curva = full, centro, z, alt, anel, curva

    def zb(self, x):
        return self.z + self.curva * x * x

    def ponto(self, i, s, t):
        """Ponto no dorso: entre os vértices i e i+1 do contorno (s), do centro (t=0) à borda (t=1)."""
        n = len(self.full)
        a, b = self.full[i % n], self.full[(i + 1) % n]
        bx, by = a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s
        cx, cy = self.centro
        x, y = cx + (bx - cx) * t, cy + (by - cy) * t
        za = self.z + self.alt
        zi = self.zb(x) + self.alt * 0.7
        ze = self.zb(x)
        if t <= self.anel:
            zz = za + (zi - za) * (t / self.anel)
        else:
            zz = zi + (ze - zi) * ((t - self.anel) / (1 - self.anel))
        return (x, y, zz)

    def altura(self, x, y):
        """Altura do dorso em (x, y) (interpola entre ápice, anel interno e borda)."""
        cx, cy = self.centro
        dx, dy = x - cx, y - cy
        if abs(dx) + abs(dy) < 1e-9:
            return self.z + self.alt
        melhor = None
        n = len(self.full)
        for i in range(n):
            ax, ay = self.full[i]
            bx, by = self.full[(i + 1) % n]
            ex, ey = bx - ax, by - ay
            den = dx * ey - dy * ex
            if abs(den) < 1e-12:
                continue
            u = ((ax - cx) * ey - (ay - cy) * ex) / den
            s = ((ax - cx) * dy - (ay - cy) * dx) / den
            if -1e-6 <= s <= 1 + 1e-6 and u > 0:
                melhor = u if melhor is None else min(melhor, u)
        t = min(1.0, 1.0 / melhor) if melhor else 1.0
        za = self.z + self.alt
        bxe, bye = cx + dx * (melhor or 1), cy + dy * (melhor or 1)
        zi = self.zb(bxe * self.anel) + self.alt * 0.7
        ze = self.zb(bxe)
        if t <= self.anel:
            return za + (zi - za) * (t / self.anel)
        return zi + (ze - zi) * ((t - self.anel) / (1 - self.anel))

    def em(self, x, y, dz=0.0):
        return (x, y, self.altura(x, y) + dz)

    def olhos(self, x, y, r, cor='olho'):
        """Par de olhos no dorso (raias, violas, cação-anjo)."""
        L.olhos(self.em(x, y, r * 0.2), r, cor=c(cor))

    def mancha(self, x, y, tam, cor, rot_z=0.0, dz=0.004, par=False):
        for s in ((1, -1) if par else (1,)):
            L.mancha(self.em(s * x, y, dz), (tam[0], tam[1], 0.008), c(cor), rot=(0, 0, s * rot_z))

    def pintas(self, n, tam, cor, t=(0.25, 0.9), semente=1, so=None, alongar=1.0):
        rnd = random.Random(semente)
        feitas = 0
        while feitas < n:
            i = rnd.randrange(len(self.full))
            p = self.ponto(i, rnd.random(), rnd.uniform(*t))
            if so and not so(p):
                continue
            L.mancha((p[0], p[1], p[2] + 0.004), (tam, tam * alongar, 0.008), c(cor), rot=(0, 0, rnd.uniform(0, 180)))
            feitas += 1


def disco(meio, alt, cor, ventre='ventre', z=0.0, alt_baixo=None, centro=(0, 0), anel=0.5, curva=0.0):
    """Disco facetado de raia: contorno `meio` (metade +X) espelhado, borda fina em z (curvada por
    `curva`·x²), anel interno elevado e ápice no `centro`; dorso em `cor`, ventre em `ventre`."""
    full = list(meio) + [(-x, y) for x, y in reversed(meio[1:-1])]
    ab = alt * 0.6 if alt_baixo is None else alt_baixo
    cx, cy = centro
    bm = bmesh.new()

    def zb(x):
        return z + curva * x * x

    borda = [bm.verts.new((x, y, zb(x))) for x, y in full]
    cima = [bm.verts.new((cx + (x - cx) * anel, cy + (y - cy) * anel, zb(x * anel) + alt * 0.7)) for x, y in full]
    baixo = [bm.verts.new((cx + (x - cx) * anel, cy + (y - cy) * anel, zb(x * anel) - ab * 0.7)) for x, y in full]
    ap_c = bm.verts.new((cx, cy, z + alt))
    ap_b = bm.verts.new((cx, cy, z - ab))
    n = len(full)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((borda[i], borda[j], cima[j], cima[i]))
        bm.faces.new((cima[i], cima[j], ap_c))
        f1 = bm.faces.new((borda[j], borda[i], baixo[i], baixo[j]))
        f2 = bm.faces.new((baixo[j], baixo[i], ap_b))
        f1.material_index = f2.material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = L._objeto(bm, c(cor), 'disco')
    ob.data.materials.append(L.material(c(ventre or cor)))
    return Disco(full, centro, z, alt, anel, curva)


def meio_losango(comp, larg, ponta_y=0.0, bojo=0.0, bojo_tras=0.03, focinho=0.0, pelvica=True):
    """Metade de disco losangular (raias, violas): focinho em y=-comp/2, ponta da asa em (larg/2, ponta_y);
    `bojo` > 0 deixa a borda da frente convexa, < 0 côncava; `focinho` puxa a ponta do focinho para frente."""
    h, w = comp / 2, larg / 2
    sn = (0, -h - focinho)
    dx, dy = w, ponta_y + h
    m = math.hypot(dx, dy)
    nx, ny = dy / m, -dx / m
    pts = [sn]
    for t in (0.18, 0.45, 0.75):
        bx, by = w * t, -h + dy * t
        k = math.sin(math.pi * t) * bojo
        pts.append((bx + nx * k, by + ny * k))
    pts.append((w, ponta_y))
    ex, ey = w * 0.28, h * 0.78
    pts.append((w + (ex - w) * 0.4 + bojo_tras, ponta_y + (ey - ponta_y) * 0.4 + bojo_tras))
    pts.append((ex, ey))
    if pelvica:
        pts += [(w * 0.3, h * 0.98), (w * 0.12, h * 1.02)]
    pts.append((0, h * 0.95))
    return pts


def meio_redondo(r, larg=1.0, n=7, entalhe=0.0, pelvica=False):
    """Metade de disco arredondado (raia-disco, raia-elétrica): `entalhe` recua o meio da frente."""
    pts = []
    for k in range(n + 1):
        a = -math.pi / 2 + math.pi * k / n
        pts.append((r * larg * math.cos(a) if 0 < k < n else 0.0, r * math.sin(a)))
    if entalhe:
        pts[0] = (0, -r + entalhe)
        pts.insert(1, (r * 0.12, -r * 0.985))
    if pelvica:
        pts.insert(-1, (r * 0.25, r * 1.08))
    return pts


def meio_manta(comp, span, varrido=0.12, onda=0.0, cabeca=0.11):
    """Metade de manta/raia-águia: cabeça larga na frente, asas falcadas varridas para trás com ponta fina.
    `onda` > 0 faz a borda da frente côncava perto da cabeça e convexa depois (manta-vampira)."""
    h, w = comp / 2, span / 2
    return [(0, -h), (w * cabeca, -h), (w * 0.28, -h * 0.82 + onda * comp), (w * 0.55, -h * 0.4 - onda * comp),
            (w * 0.82, h * 0.05), (w, h * 0.35 + varrido), (w * 0.9, h * 0.42 + varrido),
            (w * 0.62, h * 0.3), (w * 0.35, h * 0.45), (w * 0.17, h * 0.85), (w * 0.08, h), (0, h * 0.95)]


def lobos_cefalicos(x, y, z, comp, cor, r=0.035):
    """Par de lobos cefálicos das mantas projetados para a frente."""
    L.par(L.tubo, [(x, y, z), (x * 1.05, y - comp * 0.6, z - comp * 0.15), (x * 1.1, y - comp, z - comp * 0.32)],
          [(r * 0.45, r), (r * 0.4, r * 0.8), (r * 0.25, r * 0.5)], c(cor), lados=4)


def cauda_chicote(y0, comp, r0, cor, z=0.0, ferrao=None, lados=4, queda=0.0):
    """Cauda fina de raia (chicote) com ferrão opcional (cor) perto da base."""
    L.tubo([(0, y0, z), (0, y0 + comp * 0.35, z - queda * 0.3), (0, y0 + comp, z - queda)],
           [r0, r0 * 0.55, 0.0], c(cor), lados=lados)
    if ferrao:
        yf = y0 + comp * 0.2
        L.cano((0, yf, z + r0 * 0.4), (0, yf + comp * 0.12, z + r0 * 0.9), r0 * 0.25, c(ferrao), lados=3, r2=0)


def cauda_grossa(y0, comp, r0, cor, z=0.0, dorsais=2, caudal_alt=0.06, cor_nad=None, ventre=None,
                 d_alt=0.05, lados=6, larg=None):
    """Cauda carnuda de viola, raia-elétrica, cação-anjo e raia-de-ferrão curto: tronco cônico com
    `dorsais` nadadeiras e nadadeira caudal no fim. Devolve o Corpo da cauda."""
    lg = r0 if larg is None else larg
    est = [(y0, z, lg, r0), (y0 + comp * 0.5, z, lg * 0.6, r0 * 0.65), (y0 + comp, z, lg * 0.22, r0 * 0.28)]
    cp = corpo(est, cor, ventre, lados=lados)
    cn = cor_nad or cor
    for k in range(dorsais):
        yy = y0 + comp * (0.38 + 0.25 * k)
        nadadeira(cp, yy, comp * 0.13, d_alt * (1 - 0.15 * k), cn, recuo=comp * 0.06, afundar=0.7)
    yc = y0 + comp
    zz, rx, rz = cp.em(yc)
    L.lamina([(-comp * 0.12, rz * 0.6), (-0.02, caudal_alt), (0.04, caudal_alt * 0.6), (0.05, -caudal_alt * 0.5),
              (-0.01, -caudal_alt * 0.6), (-comp * 0.12, -rz * 0.6)], 0.015, c(cn), pos=(0, yc, zz))
    return cp


def serra(y_base, comp, larg, cor, z=0.0, dentes=11, esp=0.02, cor_dente='pinta'):
    """Rostro do peixe-serra: lâmina chata com dentes laterais."""
    full = [(0, y_base - comp - 0.005), (larg * 0.42, y_base - comp), (larg * 0.5, y_base + 0.02),
            (-larg * 0.5, y_base + 0.02), (-larg * 0.42, y_base - comp)]
    L.prisma(full, esp, (0, 0, z), c(cor), eixo='Z')
    for k in range(dentes):
        t = (k + 0.5) / dentes
        y = y_base - comp * t
        w = larg * (0.5 - 0.08 * t)
        for s in (1, -1):
            L.prisma([(s * w * 0.98, y - 0.006), (s * (w + larg * 0.38), y + 0.004), (s * w * 0.98, y + 0.01)],
                     esp * 0.6, (0, 0, z), c(cor_dente), eixo='Z')


def espinhos(pontos, h, r, cor, incl=0.3):
    """Fileira de espinhos/tubérculos cônicos (4 tris cada) inclinados para trás."""
    for x, y, z in pontos:
        L.cano((x, y, z - h * 0.2), (x, y + h * incl, z + h), r, c(cor), lados=3, r2=0)


def cabeca_aguia(y0, y1, larg, alt, cor, z=0.0, ventre='ventre'):
    """Cabeça saliente das raias-sapo (raias-águia), à frente do disco, um pouco acima dele."""
    est = [(y0, z + alt * 0.3, larg * 0.55, alt * 0.45), (y0 + (y1 - y0) * 0.3, z + alt * 0.45, larg, alt * 0.8),
           (y1, z + alt * 0.3, larg * 0.9, alt)]
    return corpo(est, cor, ventre, lados=6)
