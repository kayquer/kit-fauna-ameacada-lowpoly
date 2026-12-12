"""
Moldes do lote de mamíferos gerais (carnívoros, cervídeos, porcos-do-mato, anta, xenartros, cetáceos, sirênios,
roedores, morcegos e marsupiais): planos de corpo paramétricos e cores próprias do lote.

    from _moldes import mamiferos_gerais as M

Convenção de eixos igual à do kit: cabeça para -Y, dorso para +Z, lado direito em +X. Os quadrúpedes têm o tronco
centrado em y = 0 na altura `alt`; os aquáticos são montados direto pelo perfil (y, z, rx, rz).
"""
import math
import random

from mathutils import Vector

import lib as L

L.PALETA.update({
    'mamiferos_gerais_puma': '#b88a58',
    'mamiferos_gerais_anta': '#4a423d',
    'mamiferos_gerais_baleia_azul': '#6a87a3',
    'mamiferos_gerais_baleia_escura': '#3d4650',
    'mamiferos_gerais_cachalote': '#5a5652',
    'mamiferos_gerais_rosa_boto': '#e8a2a6',
    'mamiferos_gerais_peixe_boi': '#80878a',
    'mamiferos_gerais_ruivo_lobo': '#c65a22',
    'mamiferos_gerais_membrana': '#3e2d25',
    'mamiferos_gerais_morcego': '#6b4a35',
    'mamiferos_gerais_areia_duna': '#d8c290',
    'mamiferos_gerais_cinza_raposa': '#a39d92',
    'mamiferos_gerais_laranja_prea': '#c97b3c',
    'mamiferos_gerais_casco_tatu': '#6b5545',
    'mamiferos_gerais_casco_claro': '#c9a77a',
    'mamiferos_gerais_queixada': '#2e2b29',
    'mamiferos_gerais_veado': '#b4683a',
    'mamiferos_gerais_galhada': '#d6c3a0',
    'mamiferos_gerais_espinho': '#6e6258',
    'mamiferos_gerais_incisivo': '#e98a2a',
    'mamiferos_gerais_cinza_rato': '#8d8273',
    'mamiferos_gerais_toninha': '#9a8f84',
    'mamiferos_gerais_geoffroyi': '#c8b487',
    'mamiferos_gerais_colocolo': '#a3825e',
    'mamiferos_gerais_ariranha': '#4b3426',
})

# perfil do tronco: (fração do comprimento, escala de rx, escala de rz, deslocamento em z)
PERFIL = ((0.0, 0.55, 0.6, 0.0), (0.12, 0.95, 0.95, 0.0), (0.5, 1.0, 1.0, 0.0), (0.88, 0.97, 0.97, 0.0),
          (1.0, 0.6, 0.65, 0.0))


def _perfil(perfil):
    out = []
    for p in perfil:
        if len(p) == 3:
            f, s, dz = p
            out.append((f, s, s, dz))
        else:
            out.append(tuple(p))
    return out


def tronco(comp, alt, rx, rz, cor, perfil=None, lados=8, ventre=None, ventre_esc=(0.72, 0.5)):
    """Tronco de quadrúpede (tubo do peito, -Y, ao quadril, +Y) e faixa de ventre opcional. Devolve `info`."""
    pf = _perfil(perfil or PERFIL)
    y0 = -comp / 2
    L.tubo([(0, y0 + f * comp, alt + dz) for f, sx, sz, dz in pf], [(rx * sx, rz * sz) for f, sx, sz, dz in pf],
           cor, lados=lados)
    if ventre:
        sel = pf[1:-1]
        L.tubo([(0, y0 + f * comp, alt + dz - rz * sz * 0.6) for f, sx, sz, dz in sel],
               [(rx * sx * ventre_esc[0], rz * sz * ventre_esc[1]) for f, sx, sz, dz in sel], ventre, lados=6)
    return dict(comp=comp, alt=alt, rx=rx, rz=rz, y0=y0, y1=comp / 2, perfil=pf)


def secao(info, f):
    """(rx, rz, z do centro) do tronco na fração f do comprimento."""
    pf = info['perfil']
    for (fa, xa, za, da), (fb, xb, zb, db) in zip(pf, pf[1:]):
        if fa <= f <= fb:
            t = (f - fa) / max(fb - fa, 1e-6)
            return (info['rx'] * (xa + (xb - xa) * t), info['rz'] * (za + (zb - za) * t),
                    info['alt'] + da + (db - da) * t)
    f0, x0, z0, d0 = pf[-1]
    return info['rx'] * x0, info['rz'] * z0, info['alt'] + d0


def y_de(info, f):
    return info['y0'] + f * info['comp']


def na_pele(info, f, ang, fator=0.97):
    """(pos, rot) na pele do tronco na fração f e no ângulo ang (0 = lado +X, 90 = dorso, 180 = lado -X)."""
    rx, rz, zc = secao(info, f)
    return L.na_superficie((0, zc), (rx * fator, rz * fator), ang, y_de(info, f))


def pintas(info, n, cor, tam=(0.03, 0.035, 0.012), seed=1, f=(0.12, 0.88), angs=((8, 80), (100, 172)), fator=0.97):
    """Manchas espalhadas sobre o tronco (rosetas, pintas, salpicado)."""
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(*rnd.choice(angs))
        pos, rot = na_pele(info, rnd.uniform(*f), a, fator)
        t = tam if not callable(tam) else tam(rnd)
        L.mancha(pos, t, cor, rot=rot)


def listras(info, fs, cor, ang=(20, 160), larg=0.02, fator=0.99, passos=3):
    """Faixas transversais sobre o dorso: cada fração em `fs` vira uma fileira de manchas de ang[0] a ang[1]."""
    for f in fs:
        for i in range(passos):
            a = ang[0] + (ang[1] - ang[0]) * (i + 0.5) / passos
            rx, rz, zc = secao(info, f)
            pos, rot = na_pele(info, f, a, fator)
            comp_arco = (ang[1] - ang[0]) / passos * math.pi / 180 * (rx + rz) / 2 * 0.62
            L.mancha(pos, (comp_arco, larg, 0.01 + larg * 0.3), cor, rot=rot)


def pernas(info, r, cor, cor_inf=None, pe=None, cor_pe=None, lados=5, afast=0.6, fd=0.14, ft=0.86, hock=0.12,
           joelho=0.45, r_coxa=1.35, so=None):
    """Quatro patas (dianteiras retas, traseiras com jarrete para trás). pe = (larg, comp, alt) de casco/pata."""
    alt = info['alt']
    yd, yt = y_de(info, fd), y_de(info, ft)
    ph = pe[2] if pe else 0.0
    ci = cor_inf or cor
    for sx in (1, -1):
        rx_d = secao(info, fd)[0] * afast
        rx_t = secao(info, ft)[0] * afast
        if so in (None, 'dianteiras'):
            x = rx_d * sx
            a, b, c = (x, yd, alt), (x, yd + 0.01 * alt, alt * joelho), (x, yd - 0.02 * alt, ph)
            L.tubo([a, b], [r * r_coxa, r * 0.95], cor, lados=lados)
            L.tubo([b, c], [r * 0.95, r * 0.75], ci, lados=lados)
            if pe:
                L.caixa(pe, (x, c[1] - pe[1] * 0.2, 0), cor_pe or ci)
        if so in (None, 'traseiras'):
            x = rx_t * sx
            a, b, c = (x, yt, alt), (x, yt + hock * alt, alt * 0.33), (x, yt + 0.04 * alt, ph)
            L.tubo([a, b], [r * r_coxa * 1.1, r * 0.9], cor, lados=lados)
            L.tubo([b, c], [r * 0.9, r * 0.72], ci, lados=lados)
            if pe:
                L.caixa(pe, (x, c[1] - pe[1] * 0.2, 0), cor_pe or ci)


def _dir(ang):
    a = math.radians(ang)
    return Vector((0, -math.cos(a), -math.sin(a)))


def cabeca(nuca, comp, r, cor, ang=10, focinho=0.45, r_focinho=None, cor_focinho=None, larg=1.0, alto=1.0, lados=6,
           nariz='focinho', r_olho=None, olho_cor='olho', olho_pos=0.5):
    """
    Cabeça em tubo que sai da nuca na direção `ang` (graus abaixo da horizontal, para -Y): crânio de raio r e
    focinho de raio r_focinho na última fração `focinho` do comprimento. Põe olhos e nariz. Devolve dict de pontos.
    """
    nuca = Vector(nuca)
    d = _dir(ang)
    rf = r_focinho if r_focinho is not None else r * 0.5
    p1 = nuca + d * comp * 0.3
    p2 = nuca + d * comp * (1 - focinho)
    pt = nuca + d * comp
    if cor_focinho:
        L.tubo([nuca, p1, p2], [(r * 0.75 * larg, r * 0.75 * alto), (r * larg, r * alto),
                                (rf * 1.1 * larg, rf * 1.1 * alto)],
               cor, lados=lados)
        L.tubo([p2 - d * comp * 0.04, pt], [(rf * 1.14 * larg, rf * 1.14 * alto), (rf * 0.8 * larg, rf * 0.8 * alto)],
               cor_focinho, lados=lados)
    else:
        L.tubo([nuca, p1, p2, pt], [(r * 0.75 * larg, r * 0.75 * alto), (r * larg, r * alto),
                                    (rf * 1.1 * larg, rf * 1.1 * alto), (rf * 0.8 * larg, rf * 0.8 * alto)],
               cor, lados=lados)
    if nariz:
        rn = rf * 0.8
        L.mancha(tuple(pt + d * rn * 0.15), (rn * 0.7 * larg, rn * 0.35, rn * 0.55 * alto), nariz)
    e = nuca + d * comp * (0.3 + 0.25 * olho_pos) + Vector((0, 0, r * alto * 0.38))
    olho = (r * larg * 0.72, e.y, e.z)
    if olho_cor:
        L.olhos(olho, r_olho or r * 0.16, olho_cor)
    return dict(nuca=nuca, cranio=p1, base_focinho=p2, ponta=pt, d=d, r=r, rf=rf, larg=larg, alto=alto, olho=olho)


def orelhas(pos, alt, larg, cor, tipo='pontuda', inclina=15, frente=0, cor_dentro=None, esp=None):
    """Par de orelhas (pos = orelha do lado +X, na base). 'pontuda' = cone de 4 lados; 'redonda' = disco de frente."""
    x, y, z = pos
    for sx in (1, -1):
        if tipo == 'pontuda':
            L.cone(larg, alt, (x * sx, y, z), cor, lados=4, rot=(-frente, inclina * sx, 0))
            if cor_dentro:
                L.cone(larg * 0.6, alt * 0.75, (x * sx, y - larg * 0.45, z + alt * 0.05), cor_dentro, lados=3,
                       rot=(-frente, inclina * sx, 0))
        else:
            n = 6
            t = math.radians(inclina) * sx
            pts = []
            for k in range(n):
                a = 2 * math.pi * k / n
                u, v = larg * math.cos(a), alt * 0.5 * (1 + math.sin(a))
                pts.append((u * math.cos(t) + v * math.sin(t), -u * math.sin(t) + v * math.cos(t)))
            L.prisma(pts, esp or larg * 0.25, (x * sx, y, z), cor, eixo='Y')
            if cor_dentro:
                pts2 = [(u * 0.62, v * 0.62 + alt * 0.12) for u, v in pts]
                L.prisma(pts2, (esp or larg * 0.25) * 0.4, (x * sx, y - (esp or larg * 0.25) * 0.6, z), cor_dentro,
                         eixo='Y')


def cauda(base, comp, r, cor, ang=20, curva=10, n=4, afina=0.35, ponta_cor=None, ponta_frac=0.25, lados=5, chao=0.02,
          lateral=0.0, raios=None):
    """Cauda em tubo a partir de `base` indo para +Y, caindo `ang` graus e curvando `curva` graus por segmento."""
    p = Vector(base)
    pts = [p.copy()]
    a = ang
    seg = comp / n
    for i in range(n):
        ar = math.radians(a)
        p = p + Vector((lateral * seg, math.cos(ar) * seg, -math.sin(ar) * seg))
        p.z = max(p.z, chao)
        pts.append(p.copy())
        a += curva
    rs = raios or [r * (1 - (1 - afina) * i / n) for i in range(n + 1)]
    if ponta_cor:
        k = max(1, int(round(n * (1 - ponta_frac))))
        L.tubo([tuple(q) for q in pts[:k + 1]], rs[:k + 1], cor, lados=lados)
        L.tubo([tuple(q) for q in pts[k - 0:]], [x * 1.06 for x in rs[k:]], ponta_cor, lados=lados)
    else:
        L.tubo([tuple(q) for q in pts], rs, cor, lados=lados)
    return pts


def quadrupede(cor, comp, alt, rx, rz, perna_r, cor_ventre=None, perfil=None, lados=8, cor_perna=None, pe=None,
               cor_pe=None, perna_lados=5, afast=0.6, fd=0.14, ft=0.86, hock=0.12,
               pescoco=None, cab=None, orelha=None, cau=None):
    """
    Quadrúpede completo: tronco, patas, pescoço (opcional), cabeça, orelhas e cauda.
    pescoco = dict(comp, ang (graus acima da horizontal), r, cor?); cab = kwargs de `cabeca` (comp, r, ...);
    orelha = dict(alt, larg, tipo, inclina, cor?, cor_dentro?, dx, dy, dz em frações do raio do crânio);
    cau = kwargs de `cauda` (comp, r, ...). Devolve info com 'cab' (pontos da cabeça) e 'cauda' (pontos).
    """
    info = tronco(comp, alt, rx, rz, cor, perfil=perfil, lados=lados, ventre=cor_ventre)
    pernas(info, perna_r, cor, cor_inf=cor_perna, pe=pe, cor_pe=cor_pe, lados=perna_lados, afast=afast, fd=fd, ft=ft,
           hock=hock)
    rx0, rz0, z0 = secao(info, 0.06)
    if pescoco:
        pc = dict(pescoco)
        a = math.radians(pc.get('ang', 35))
        base = Vector((0, y_de(info, pc.get('f', 0.08)), z0 + rz0 * pc.get('dz', 0.3)))
        nuca = base + Vector((0, -math.cos(a), math.sin(a))) * pc['comp']
        L.tubo([tuple(base), tuple(nuca)], [pc.get('r_base', pc['r'] * 1.3), pc['r']], pc.get('cor', cor),
               lados=pc.get('lados', 6))
    else:
        nuca = Vector((0, info['y0'] + rx0 * 0.1, z0 + rz0 * 0.35))
    c = dict(cab or {})
    c.setdefault('comp', comp * 0.3)
    c.setdefault('r', rx * 0.8)
    cc = c.pop('cor', cor)
    ch = cabeca(tuple(nuca), c.pop('comp'), c.pop('r'), cc, **c)
    info['cab'] = ch
    if orelha:
        o = dict(orelha)
        r = ch['r']
        p1 = ch['cranio']
        pos = (r * ch['larg'] * o.pop('dx', 0.55), p1.y + r * o.pop('dy', 0.25),
               p1.z + r * ch['alto'] * o.pop('dz', 0.7))
        orelhas(pos, o.pop('alt'), o.pop('larg'), o.pop('cor', cc), **o)
    if cau:
        k = dict(cau)
        rxe, rze, ze = secao(info, 0.97)
        base = (0, y_de(info, 0.97), ze + rze * k.pop('dz', 0.3))
        info['cauda'] = cauda(base, k.pop('comp'), k.pop('r'), k.pop('cor', cor), **k)
    return info


# --- cervídeos -----------------------------------------------------------------------------------------------

def galhada(base, tipo, tam, cor='mamiferos_gerais_galhada', r=None):
    """Par de chifres (pos = base do lado +X). tipo: 'espeto', 'campeiro' (3 pontas), 'cervo' (bifurcado duplo)."""
    r = r or tam * 0.06
    x, y, z = base
    for sx in (1, -1):
        def P(dx, dy, dz):
            return (x * sx + dx * sx * tam, y + dy * tam, z + dz * tam)
        if tipo == 'espeto':
            L.cano(P(0, 0, 0), P(0.05, 0.25, 0.9), r, cor, lados=4, r2=r * 0.25)
        elif tipo == 'campeiro':
            L.cano(P(0, 0, 0), P(0.15, 0.1, 0.55), r, cor, lados=4, r2=r * 0.8)
            L.cano(P(0.15, 0.1, 0.55), P(0.2, 0.35, 1.0), r * 0.8, cor, lados=4, r2=r * 0.25)
            L.cano(P(0.12, 0.08, 0.45), P(0.18, -0.25, 0.75), r * 0.7, cor, lados=4, r2=r * 0.2)
            L.cano(P(0.17, 0.2, 0.75), P(0.3, 0.05, 1.0), r * 0.6, cor, lados=4, r2=r * 0.2)
        else:
            L.cano(P(0, 0, 0), P(0.2, 0.05, 0.45), r, cor, lados=4, r2=r * 0.85)
            L.cano(P(0.2, 0.05, 0.45), P(0.18, -0.25, 0.75), r * 0.75, cor, lados=4, r2=r * 0.25)
            L.cano(P(0.2, 0.05, 0.45), P(0.35, 0.2, 0.8), r * 0.85, cor, lados=4, r2=r * 0.7)
            L.cano(P(0.35, 0.2, 0.8), P(0.3, 0.05, 1.12), r * 0.7, cor, lados=4, r2=r * 0.2)
            L.cano(P(0.35, 0.2, 0.8), P(0.52, 0.4, 1.05), r * 0.7, cor, lados=4, r2=r * 0.2)


# --- aquáticos (cetáceos e sirênios) -------------------------------------------------------------------------

def corpo_aquatico(perfil, cor, ventre=None, lados=8, ventre_esc=(0.82, 0.62), ventre_dz=0.42, ventre_sel=None):
    """Corpo em tubo pelo perfil [(y, z, rx, rz), ...] (focinho em -Y) e ventre claro opcional."""
    L.tubo([(0, y, z) for y, z, rx, rz in perfil], [(rx, rz) for y, z, rx, rz in perfil], cor, lados=lados)
    if ventre:
        sel = perfil[ventre_sel[0]:ventre_sel[1]] if ventre_sel else perfil[1:-1]
        L.tubo([(0, y, z - rz * ventre_dz) for y, z, rx, rz in sel],
               [(rx * ventre_esc[0], rz * ventre_esc[1]) for y, z, rx, rz in sel], ventre, lados=6)


def na_perfil(perfil, ang, y, fator=0.95):
    """Ponto na pele de um corpo_aquatico (seção interpolada do perfil na posição y) → (pos, rot) de uma mancha.
    `fator` < 1 encosta a mancha nas faces do tubo facetado (que ficam dentro da elipse dos vértices)."""
    for (y0, z0, rx0, rz0), (y1, z1, rx1, rz1) in zip(perfil, perfil[1:]):
        if y0 <= y <= y1:
            t = (y - y0) / (y1 - y0)
            z, rx, rz = z0 + (z1 - z0) * t, rx0 + (rx1 - rx0) * t, rz0 + (rz1 - rz0) * t
            return L.na_superficie((0, z), (rx * fator, rz * fator), ang, y)
    raise ValueError(y)


def caudal(pos, larg, comp, cor, esp=0.02, forma='baleia'):
    """Nadadeira caudal horizontal (vista de cima) com a raiz em pos. 'baleia' = lobos pontudos; 'remo' = peixe-boi."""
    w, c = larg / 2, comp
    if forma == 'remo':
        pts = []
        for k in range(10):
            a = math.pi * 2 * k / 10
            pts.append((w * math.cos(a), c * 0.5 + c * 0.5 * math.sin(a)))
    else:
        meio = [(0.0, c * 0.05), (w * 0.3, c * 0.25), (w, c * 0.75), (w * 0.9, c * 1.0), (w * 0.45, c * 0.78),
                (0.0, c * 0.88)]
        pts = meio + [(-u, v) for u, v in reversed(meio[1:-1])]
    L.prisma(pts, esp, pos, cor, eixo='Z')


def dorsal(pos, comp, alt, cor, esp=0.02, forma='falcada'):
    """Nadadeira dorsal (silhueta lateral) com a base centrada em pos."""
    c, h = comp, alt
    if forma == 'triangular':
        pts = [(-c * 0.5, 0), (c * 0.05, h), (c * 0.5, 0)]
    elif forma == 'corcova':
        pts = [(-c * 0.5, 0), (-c * 0.2, h * 0.8), (c * 0.15, h), (c * 0.5, 0)]
    else:
        pts = [(-c * 0.5, 0), (c * 0.15, h * 0.75), (c * 0.5, h), (c * 0.3, h * 0.35), (c * 0.5, 0)]
    L.lamina(pts, esp, cor, pos=pos)


def peitorais(pos, comp, larg, cor, cai=30, recua=35, esp=0.02, forma='ponta'):
    """Par de nadadeiras peitorais saindo dos flancos (pos = raiz do lado +X)."""
    w, c = larg, comp
    if forma == 'remo':
        base = [(0, -w * 0.5), (c * 0.5, -w * 0.6), (c * 0.95, -w * 0.25), (c, w * 0.15), (c * 0.75, w * 0.5),
                (0, w * 0.5)]
    else:
        base = [(0, -w * 0.5), (c * 0.7, -w * 0.25), (c, w * 0.2), (c * 0.8, w * 0.4), (0, w * 0.5)]
    t = math.radians(recua)
    rot_pts = [(u * math.cos(t) - v * math.sin(t), u * math.sin(t) + v * math.cos(t)) for u, v in base]
    x, y, z = pos
    for sx in (1, -1):
        L.prisma([(u * sx, v) for u, v in rot_pts], esp, (x * sx, y, z), cor, eixo='Z', rot=(0, cai * sx, 0))


# --- morcegos -------------------------------------------------------------------------------------------------

def morcego(cor, membrana, env=1.0, corpo=0.22, r_corpo=0.045, cab_r=0.04, focinho=0.3, orelha=(0.06, 0.035),
            orelha_cor=None, folha=None, cor_folha=None, cauda=0.0, uropatagio=True, ventre=None, osso=None,
            asa_larga=1.0, orelha_funil=False):
    """
    Morcego de asas abertas, visto voando (asas no plano horizontal). env = envergadura do modelo.
    folha = altura da folha nasal (Phyllostomidae); cauda = comprimento da cauda dentro do uropatágio.
    """
    s = env / 2
    z = 0.12
    # corpo e cabeça
    L.tubo([(0, -corpo * 0.45, z), (0, -corpo * 0.1, z + 0.005), (0, corpo * 0.35, z), (0, corpo * 0.55, z - 0.005)],
           [(r_corpo * 0.8, r_corpo * 0.7), (r_corpo, r_corpo * 0.85), (r_corpo * 0.85, r_corpo * 0.7),
            (r_corpo * 0.4, r_corpo * 0.35)], cor, lados=6)
    if ventre:
        L.tubo([(0, -corpo * 0.35, z - r_corpo * 0.35), (0, corpo * 0.3, z - r_corpo * 0.3)],
               [(r_corpo * 0.7, r_corpo * 0.5), (r_corpo * 0.6, r_corpo * 0.45)], ventre, lados=5)
    nuca = (0, -corpo * 0.42, z + 0.01)
    ch = cabeca(nuca, cab_r * (2.2 + focinho * 2.5), cab_r, cor, ang=8, focinho=focinho, r_focinho=cab_r * 0.5,
                nariz='focinho', r_olho=cab_r * 0.14, lados=6)
    oa, ol = orelha
    p1 = ch['cranio']
    if orelha_funil:
        orelhas((cab_r * 0.7, p1.y + cab_r * 0.2, p1.z + cab_r * 0.3), oa, ol, orelha_cor or cor, tipo='redonda',
                inclina=40, cor_dentro=membrana, esp=ol * 0.3)
    else:
        orelhas((cab_r * 0.55, p1.y + cab_r * 0.15, p1.z + cab_r * 0.5), oa, ol, orelha_cor or cor, inclina=22,
                frente=-12)
    if folha:
        pt = ch['ponta']
        L.prisma([(-folha * 0.22, 0), (-folha * 0.12, folha * 0.6), (0.0, folha), (folha * 0.12, folha * 0.6),
                  (folha * 0.22, 0)], 0.006, (0, pt.y + 0.01, pt.z + ch['rf'] * 0.3), cor_folha or cor, eixo='Y',
                 rot=(-10, 0, 0))
    # asas (contorno visto de cima, lado +X), dedos e antebraço
    k = asa_larga
    meio = [(0.03, -0.05 * s), (0.42 * s, -0.16 * s), (1.0 * s, -0.02 * s), (0.72 * s, 0.1 * s * k),
            (0.7 * s, 0.34 * s * k), (0.48 * s, 0.24 * s * k), (0.36 * s, 0.44 * s * k), (0.2 * s, 0.32 * s * k),
            (0.1 * s, 0.4 * s), (0.03, 0.2 * s)]
    pulso = (0.42 * s, -0.16 * s)
    for sx in (1, -1):
        L.prisma([(u * sx, v) for u, v in meio], 0.008, (0, 0, z), membrana, eixo='Z')
        L.cano((0.03 * sx, -0.05 * s, z), (pulso[0] * sx, pulso[1], z), 0.012 * s, osso or cor, lados=4)
        for tx, ty in ((1.0 * s, -0.02 * s), (0.7 * s, 0.34 * s * k), (0.36 * s, 0.44 * s * k)):
            L.cano((pulso[0] * sx, pulso[1], z + 0.004), (tx * sx, ty, z + 0.004), 0.005 * s, osso or 'preto', lados=3)
        # polegar e pé
        L.cano((pulso[0] * sx, pulso[1], z), ((pulso[0] - 0.02 * s) * sx, pulso[1] - 0.05 * s, z), 0.006 * s,
               osso or cor, lados=3)
        L.cano((0.03 * sx, corpo * 0.3, z), (0.1 * s * sx, 0.42 * s, z - 0.004), 0.01 * s, cor, lados=4)
    if uropatagio:
        L.prisma([(0.1 * s, 0.4 * s), (0.0, 0.42 * s + cauda * s), (-0.1 * s, 0.4 * s), (-0.03, corpo * 0.4),
                  (0.03, corpo * 0.4)], 0.007, (0, 0, z - 0.002), membrana, eixo='Z')
    if cauda:
        L.cano((0, corpo * 0.5, z), (0, 0.4 * s + cauda * s, z), 0.006 * s, cor, lados=3)
    return ch


# --- roedores e marsupiais -----------------------------------------------------------------------------------

def roedor(cor, comp=0.5, alt=0.12, rx=0.09, rz=0.085, ventre='creme_ventre', perna_r=0.022, cor_perna=None,
           cab_comp=0.2, cab_r=0.075, focinho=0.4, r_focinho=None, cab_ang=12, cor_focinho=None, nariz='pele_rosa',
           orelha=(0.05, 0.035), orelha_cor='pele_rosa', orelha_tipo='redonda', cauda_comp=0.45, cauda_r=0.014,
           cauda_cor=None, cauda_ponta=None, cauda_curva=-6, cauda_ang=10, perfil=None, pe=None, cor_pe='pele_rosa',
           r_olho=None, larg_cab=1.0, olho_pos=0.5):
    """Roedor/marsupial pequeno: corpo em gota, patas curtas, orelhas redondas e cauda fina (ou nenhuma)."""
    perfil = perfil or ((0.0, 0.5, 0.55, -0.01), (0.15, 0.85, 0.85, 0.0), (0.55, 1.0, 1.0, 0.005),
                        (0.85, 0.95, 0.92, 0.0), (1.0, 0.45, 0.45, -0.02))
    info = quadrupede(cor, comp, alt, rx, rz, perna_r, cor_ventre=ventre, perfil=perfil, lados=8, cor_perna=cor_perna,
                      pe=pe or (perna_r * 2.0, perna_r * 3.2, perna_r * 0.7), cor_pe=cor_pe, perna_lados=4,
                      afast=0.62, fd=0.18, ft=0.8, hock=0.25,
                      cab=dict(comp=cab_comp, r=cab_r, ang=cab_ang, focinho=focinho,
                               r_focinho=r_focinho or cab_r * 0.42, cor_focinho=cor_focinho, nariz=nariz,
                               r_olho=r_olho or cab_r * 0.17, larg=larg_cab, olho_pos=olho_pos, lados=6),
                      orelha=dict(alt=orelha[0], larg=orelha[1], tipo=orelha_tipo, cor=orelha_cor, inclina=18,
                                  dx=0.55, dy=0.45, dz=0.65) if orelha else None,
                      cau=dict(comp=cauda_comp, r=cauda_r, cor=cauda_cor or cor, ang=cauda_ang, curva=cauda_curva, n=4,
                               afina=0.5, ponta_cor=cauda_ponta, ponta_frac=0.3, lados=4, dz=0.0)
                      if cauda_comp else None)
    return info


# --- carnívoros e ungulados ----------------------------------------------------------------------------------

def felino(cor, ventre='creme_ventre', comp=1.1, alt=0.52, rx=0.15, rz=0.16, perna_r=0.05, cab_r=0.12, cab_comp=0.27,
           cor_focinho='creme_ventre', nariz='pele_rosa', orelha=(0.07, 0.05), cor_orelha=None, cauda_comp=0.8,
           cauda_r=0.04, cauda_ponta=None, cauda_ang=40, cauda_curva=-14, cor_perna=None, pescoco=(0.12, 40),
           perfil=None, r_olho=None):
    """Felino em pé: tronco longo e flexível, cabeça redonda de focinho curto, orelhas curtas e cauda longa."""
    return quadrupede(cor, comp, alt, rx, rz, perna_r, cor_ventre=ventre, perfil=perfil, cor_perna=cor_perna,
                      pe=(perna_r * 1.8, perna_r * 2.3, perna_r * 0.8), afast=0.62,
                      pescoco=dict(comp=pescoco[0], ang=pescoco[1], r=cab_r * 0.75, f=0.06, dz=0.25),
                      cab=dict(comp=cab_comp, r=cab_r, ang=8, focinho=0.32, r_focinho=cab_r * 0.55,
                               cor_focinho=cor_focinho, nariz=nariz, r_olho=r_olho or cab_r * 0.17, larg=1.05,
                               alto=0.9, olho_pos=0.75),
                      orelha=dict(alt=orelha[0], larg=orelha[1], cor=cor_orelha or cor, tipo='pontuda', inclina=16,
                                  dx=0.6, dy=0.15, dz=0.62),
                      cau=dict(comp=cauda_comp, r=cauda_r, ang=cauda_ang, curva=cauda_curva, n=4, afina=0.7,
                               ponta_cor=cauda_ponta, ponta_frac=0.25, lados=5, dz=0.45) if cauda_comp else None)


def canideo(cor, ventre='creme_ventre', comp=1.0, alt=0.5, rx=0.13, rz=0.15, perna_r=0.04, cab_r=0.1, cab_comp=0.34,
            focinho=0.5, r_focinho=None, cor_focinho=None, nariz='focinho', orelha=(0.1, 0.05), orelha_tipo='pontuda',
            cor_orelha=None, cor_dentro=None, cauda_comp=0.5, cauda_r=0.06, cauda_ponta=None, cauda_ang=50,
            cauda_curva=5, cor_perna=None, pescoco=(0.22, 38), r_pescoco=None, cor_pescoco=None, perfil=None,
            cab_ang=12, pe=None, cor_cabeca=None):
    """Canídeo em pé: peito fundo, pernas retas, focinho comprido, orelhas eretas e cauda peluda caída."""
    return quadrupede(cor, comp, alt, rx, rz, perna_r, cor_ventre=ventre, perfil=perfil, cor_perna=cor_perna,
                      pe=pe or (perna_r * 1.9, perna_r * 2.5, perna_r * 0.8), afast=0.6,
                      pescoco=dict(comp=pescoco[0], ang=pescoco[1], r=r_pescoco or cab_r * 0.8, f=0.06, dz=0.3,
                                   cor=cor_pescoco or cor),
                      cab=dict(cor=cor_cabeca or cor, comp=cab_comp, r=cab_r, ang=cab_ang, focinho=focinho,
                               r_focinho=r_focinho or cab_r * 0.45,
                               cor_focinho=cor_focinho, nariz=nariz, r_olho=cab_r * 0.15, larg=1.0, alto=0.95,
                               olho_pos=0.6),
                      orelha=dict(alt=orelha[0], larg=orelha[1], cor=cor_orelha or cor, tipo=orelha_tipo, inclina=14,
                                  dx=0.55, dy=0.15, dz=0.6, cor_dentro=cor_dentro),
                      cau=dict(comp=cauda_comp, r=cauda_r, ang=cauda_ang, curva=cauda_curva, n=3, afina=0.75,
                               ponta_cor=cauda_ponta, ponta_frac=0.34, lados=6, dz=0.35,
                               raios=[cauda_r * 0.6, cauda_r, cauda_r * 0.95, cauda_r * 0.4]))


def cervideo(cor, ventre='branco', comp=1.0, alt=0.62, rx=0.13, rz=0.15, perna_r=0.028, cab_r=0.075, cab_comp=0.26,
             cor_focinho=None, nariz='preto', orelha=(0.11, 0.045), cor_orelha=None, cor_dentro='branco',
             cauda_comp=0.12, cauda_r=0.03, cauda_cor=None, cor_perna=None, pescoco=(0.32, 55), r_pescoco=0.06,
             cor_pescoco=None, perfil=None, galho='espeto', tam_galho=0.2, cor_cabeca=None):
    """Cervídeo em pé: pernas finas e longas com cascos pretos, pescoço erguido, orelhas grandes e cauda curta."""
    info = quadrupede(cor, comp, alt, rx, rz, perna_r, cor_ventre=ventre, perfil=perfil, cor_perna=cor_perna,
                      pe=(perna_r * 1.7, perna_r * 2.0, perna_r * 1.2), cor_pe='preto', perna_lados=4, afast=0.6,
                      pescoco=dict(comp=pescoco[0], ang=pescoco[1], r=r_pescoco, r_base=r_pescoco * 1.5, f=0.08,
                                   dz=0.35, cor=cor_pescoco or cor),
                      cab=dict(cor=cor_cabeca or cor, comp=cab_comp, r=cab_r, ang=28, focinho=0.5,
                               r_focinho=cab_r * 0.5,
                               cor_focinho=cor_focinho, nariz=nariz, r_olho=cab_r * 0.17, larg=0.9, alto=0.9,
                               olho_pos=0.3),
                      orelha=dict(alt=orelha[0], larg=orelha[1], cor=cor_orelha or cor, tipo='pontuda', inclina=55,
                                  dx=0.6, dy=0.55, dz=0.5, cor_dentro=cor_dentro),
                      cau=dict(comp=cauda_comp, r=cauda_r, cor=cauda_cor or cor, ang=55, curva=10, n=2, afina=0.6,
                               lados=4, dz=0.6))
    if galho:
        ch = info['cab']
        p = ch['cranio']
        galhada((ch['r'] * 0.35, p.y + ch['r'] * 0.2, p.z + ch['r'] * 0.75), galho, tam_galho)
    return info


def rosetas(info, n, borda, centro, tam=0.03, seed=1, f=(0.12, 0.9), angs=((8, 80), (100, 172))):
    """Rosetas: mancha escura com miolo mais claro por cima (gatos-do-mato e maracajá)."""
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(*rnd.choice(angs))
        ff = rnd.uniform(*f)
        t = tam * rnd.uniform(0.8, 1.2)
        pos, rot = na_pele(info, ff, a, 0.97)
        L.mancha(pos, (t, t * 1.2, 0.012), borda, rot=rot)
        pos, rot = na_pele(info, ff, a, 1.0)
        L.mancha(pos, (t * 0.55, t * 0.7, 0.008), centro, rot=rot)


def cauda_anelada(base, comp, r, cor, cor_anel, n=6, ang=40, curva=-10, afina=0.7, lados=5, chao=0.02, ponta=None):
    """Cauda em segmentos de cores alternadas (anéis); `ponta` pinta o último segmento."""
    p = Vector(base)
    pts = [p.copy()]
    a = ang
    for i in range(n):
        ar = math.radians(a)
        p = p + Vector((0, math.cos(ar), -math.sin(ar))) * (comp / n)
        p.z = max(p.z, chao)
        pts.append(p.copy())
        a += curva
    for i in range(n):
        ra = r * (1 - (1 - afina) * i / n)
        rb = r * (1 - (1 - afina) * (i + 1) / n)
        c = cor if i % 2 == 0 else cor_anel
        if ponta and i == n - 1:
            c = ponta
        k = 1.0 if i % 2 == 0 else 1.06
        L.tubo([tuple(pts[i]), tuple(pts[i + 1])], [ra * k, rb * k], c, lados=lados)
    return pts


def base_cauda(info, dz=0.45):
    rxe, rze, ze = secao(info, 0.97)
    return (0, y_de(info, 0.97), ze + rze * dz)


def incisivos(ch, cor='mamiferos_gerais_incisivo', tam=1.0):
    """Par de incisivos à mostra sob a ponta do focinho (tuco-tuco, roedores)."""
    pt, rf = ch['ponta'], ch['rf']
    for sx in (1, -1):
        a = (rf * 0.18 * sx, pt.y + rf * 0.1, pt.z - rf * 0.45)
        L.cano(a, (a[0], a[1] - rf * 0.05, a[2] - rf * 0.7 * tam), rf * 0.16, cor, lados=4)


def mascara(ch, cor, tam=1.0):
    """Máscara escura em volta dos olhos (cuícas e catitas)."""
    x, y, z = ch['olho']
    r = ch['r'] * 0.32 * tam
    L.par(L.mancha, (x * 0.97, y + r * 0.2, z), (r * 0.45, r * 1.5, r), cor, rot=(0, 30, 0))


def espinhos(info, n, cor, comp=0.06, r=0.012, seed=3, f=(0.3, 0.95), angs=(20, 160)):
    """Espinhos/cerdas em cone saindo da pele e deitados para trás (ouriço, ratos-de-espinho)."""
    rnd = random.Random(seed)
    for _ in range(n):
        ff = rnd.uniform(*f)
        a = rnd.uniform(*angs)
        rx, rz, zc = secao(info, ff)
        ar = math.radians(a)
        p = Vector((rx * 0.9 * math.cos(ar), y_de(info, ff), zc + rz * 0.9 * math.sin(ar)))
        nrm = Vector((math.cos(ar), 0, math.sin(ar)))
        q = p + (nrm * 0.55 + Vector((0, 0.85, 0))) * comp * rnd.uniform(0.8, 1.2)
        L.cano(tuple(p), tuple(q), r, cor, lados=3, r2=0.0)
