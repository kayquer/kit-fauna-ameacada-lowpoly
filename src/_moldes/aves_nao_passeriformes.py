"""
Moldes das aves não passeriformes do kit (aves marinhas, limícolas, rapinas, corujas, urutaus, papagaios, araras,
tiribas, mutuns, jacus, beija-flores, pica-paus, socó, pato-mergulhão, azulona, rolinha). Uso nos scripts:

    from _moldes import aves_nao_passeriformes as M
    G = M.ave(comp=0.3, larg=0.1, alt=0.11, incl=55, dorso='verde_papagaio', ventre='verde_limao',
              cabeca='verde_papagaio', cab_r=0.075, bico=dict(comp=0.07, r=0.035, ang=40, curva=70, cor='bico_claro'),
              asa=dict(cor='verde_papagaio', ponta='azul'), cauda=dict(comp=0.15, larg=0.04, forma='cunha'),
              pernas=dict(alt=0.03, cor='cinza'), apoio='galho')
    M.mancha_cabeca(G, 70, 10, (0.3, 0.3, 0.1), 'vermelho')

Duas poses:
- `ave`: em pé no chão, pousada num galho (`apoio='galho'`), numa pedra ou num toco. Tronco inclinado `incl` graus
  (0 = horizontal como um maçarico, 60 = ereto como papagaio ou coruja), cabeça para -Y, cauda para +Y.
- `ave_voo`: asas abertas (aves marinhas), corpo horizontal; a maior dimensão é a envergadura.

As duas devolvem um dicionário G com os pontos de referência (centro, eixos, cabeça, bico, asas, cauda) para os
detalhes de cada espécie: manchas na cabeça (`mancha_cabeca`), no corpo (`mancha_corpo`), faixas nas asas abertas
(`faixa_asa`) e cristas (`crista`). Cores: nomes da L.PALETA ou nomes curtos das cores deste lote (função `c`).
"""
import math

from mathutils import Matrix, Vector

import lib as L

X = 'aves_nao_passeriformes_'
L.PALETA.update({
    X + 'canela': '#c98a4b',          # ventre do balança-rabo, rolinha, cara do pica-pau
    X + 'perola': '#d5dbe0',          # dorso cinza-pérola dos trinta-réis
    X + 'azul_bico': '#9cc3df',       # bico azulado do atobá-de-pé-vermelho
    X + 'bronze': '#9c7a2e',          # cauda bronzeada de beija-flor
    X + 'esmeralda': '#25b46a',       # verde brilhante dos beija-flores
    X + 'verde_folha': '#2f9a3c',     # verde dos papagaios Amazona
    X + 'azul_violeta': '#5a5fd0',    # bochecha do chauá, barriga da maitaca
    X + 'rosado': '#f5dde2',          # peito rosado do trinta-réis-róseo
    X + 'pardo_escuro': '#5a4632',    # pardelas, urutau
    X + 'ocre': '#d4a24a',            # ventre do murucututu, mesclado do urutau
    X + 'rosa_bico': '#eeb4a8',       # bico rosado dos albatrozes grandes
    X + 'azul_lear': '#2d5fb0',       # arara-azul-de-lear
    X + 'cinza_ardosia': '#4f5866',   # harpia, uiraçu
    X + 'cinza_harpia': '#9aa0a6',    # cabeça cinza da harpia
    X + 'castanho_jacu': '#6b4a2e',   # dorso dos jacus
    X + 'bordo': '#7a2a22',           # cara bordô das tiribas
    X + 'azulona': '#5f6f86',         # azulona
    X + 'ferrugem_claro': '#c5683a',  # rolinha-do-planalto, papo do maçarico
    X + 'azul_ararinha': '#3568b8',   # ararinha-azul
    X + 'cinza_ararinha': '#9db3c9',  # cabeça cinza-azulada da ararinha-azul
    X + 'cinza_aguia': '#8f969c',     # águia-cinzenta
    X + 'pele_azulada': '#cfe0ee',    # face nua da jacutinga
})


def c(nome):
    """Nome de cor curto (deste lote) ou da paleta geral."""
    if nome in L.PALETA:
        return nome
    return X + nome


def _base(e1, e2, e3, p):
    return Matrix(((e1.x, e2.x, e3.x, p.x), (e1.y, e2.y, e3.y, p.y), (e1.z, e2.z, e3.z, p.z), (0, 0, 0, 1)))


def mancha_em(p, normal, ao_longo, tam, cor):
    """Mancha (8 tris) deitada sobre a superfície: tam = (largura, comprimento ao longo de `ao_longo`, espessura)."""
    n = Vector(normal).normalized()
    a = Vector(ao_longo)
    t = (a - n * a.dot(n))
    if t.length < 1e-6:
        t = Vector((0, 0, 1)) - n * n.z
    t.normalize()
    b = t.cross(n)
    ob = L.mancha((0, 0, 0), tam, c(cor))
    ob.data.transform(_base(b, t, n, Vector(p)))
    return ob


def recortar(poli, eixo, valor, maior=True):
    """Corta um polígono 2D pelo semiplano coord[eixo] >= valor (ou <=)."""
    def dentro(p):
        return p[eixo] >= valor if maior else p[eixo] <= valor
    saida = []
    n = len(poli)
    for i in range(n):
        a, b = poli[i], poli[(i + 1) % n]
        if dentro(a):
            saida.append(a)
        if dentro(a) != dentro(b):
            t = (valor - a[eixo]) / (b[eixo] - a[eixo])
            saida.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return _limpar(saida)


def _limpar(poli, tol=1e-6):
    out = []
    for p in poli:
        if not out or abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) > tol:
            out.append(p)
    if len(out) > 1 and abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) <= tol:
        out.pop()
    return out


def _cauda_perfil(forma, cc, wr, wt):
    if forma == 'cunha':      # graduada e pontuda (araras, jandaias, tiribas)
        return [(-wr, -0.15 * cc), (wr, -0.15 * cc), (wt, 0.7 * cc), (0, cc), (-wt, 0.7 * cc)]
    if forma == 'bifurcada':  # trinta-réis, tesourões
        return [(-wr, -0.15 * cc), (wr, -0.15 * cc), (wt, cc), (wt * 0.25, 0.45 * cc), (-wt * 0.25, 0.45 * cc),
                (-wt, cc)]
    if forma == 'leque':      # arredondada e larga (mutuns, jacus, urutaus)
        return [(-wr, -0.15 * cc), (wr, -0.15 * cc), (wt, 0.75 * cc), (wt * 0.55, cc), (-wt * 0.55, cc),
                (-wt, 0.75 * cc)]
    return [(-wr, -0.15 * cc), (wr, -0.15 * cc), (wt, cc), (-wt, cc)]   # reta


def ave(comp, larg, alt, incl=0.0, dorso='cinza', ventre=None, ventre_esc=(0.8, 0.6), ventre_desl=0.4,
        cabeca=None, cab_r=None, cab_esc=(0.95, 1.1, 1.0), cab_sub=2, pescoco=0.0, pesc_ang=60.0, pesc_r=None,
        pesc_cor=None, bico=None, asa=None, cauda=None, pernas=None, olho=None, apoio=None, apoio_r=None,
        apoio_comp=None, apoio_cor='madeira_escura', apoio_y=None, lados=8, z_corpo=None):
    """
    Ave em pé/pousada. comp = comprimento do tronco; larg, alt = semieixos da seção (x, altura).
    bico = dict(comp, r, ang (graus para baixo), curva (graus a mais na ponta), alt (achatamento), cor, mand (cor
    da mandíbula inferior, opcional), el (altura da base na cabeça, graus)).
    asa = dict(cor, extra (além da traseira, fração de comp), ponta (cor das primárias), alt, ponta_ini).
    cauda = dict(comp, larg, ponta, forma ('reta', 'cunha', 'bifurcada', 'leque'), cor, ang, cor_ponta, frac_ponta).
    pernas = dict(alt, r, cor, afast, s, pe, y_pe).  apoio = None (chão), 'galho', 'pedra' ou 'toco'.
    """
    a = math.radians(incl)
    d = Vector((0, -math.cos(a), math.sin(a)))     # para a frente (cabeça)
    n = Vector((0, math.sin(a), math.cos(a)))      # dorso
    tr = -d
    cab_r = cab_r or alt * 0.6
    cabeca = cabeca or dorso
    G = {'comp': comp, 'larg': larg, 'alt': alt, 'd': d, 'n': n, 'incl': incl, 'cab_r': cab_r, 'cab_esc': cab_esc}

    # apoio
    z0 = 0.0
    if apoio == 'galho':
        rg = apoio_r or larg * 0.35
        lg = apoio_comp or larg * 5
        yg = 0.0
        if pernas:
            yg = (pernas.get('s', 0.05) * comp) * tr.y
        L.cano((-lg / 2, yg, rg), (lg / 2, yg, rg), rg, apoio_cor, lados=6, nome='galho')
        z0 = 2 * rg * 0.92
        G['galho'] = (yg, rg)
    elif apoio == 'pedra':
        rp = apoio_r or larg * 2.2
        L.cupula(rp, (0, 0, 0), 'pedra', lados=7, aneis=2, escala=(1.0, 1.3, 0.45), nome='pedra')
        z0 = rp * 0.45 * 0.9
    elif apoio == 'toco':
        rp = apoio_r or larg * 0.8
        hp = apoio_comp or comp * 0.5
        L.cilindro(rp, hp, (0, comp * 0.1 if apoio_y is None else apoio_y, 0), apoio_cor, lados=7, r_topo=rp * 0.85,
                   nome='toco')
        z0 = hp
    G['z0'] = z0

    # altura do centro
    if pernas:
        pa = pernas.get('alt', alt * 0.6)
        s_l = pernas.get('s', 0.05)
        zc = z0 + pa + math.sin(a) * s_l * comp + math.cos(a) * alt * 0.55
    else:
        zc = z_corpo if z_corpo is not None else z0 + alt * 0.95
    C = Vector((0, 0, zc))
    G['C'] = C

    # tronco
    ss = [-0.5, -0.32, 0.0, 0.3, 0.5]
    fr = [0.3, 0.8, 1.0, 0.9, 0.55]
    L.tubo([tuple(C + d * (s * comp)) for s in ss], [(larg * f, alt * f) for f in fr], c(dorso), lados=lados,
           nome='tronco')
    if ventre:
        vs = [-0.36, 0.0, 0.34]
        vf = [0.6, 1.0, 0.78]
        L.tubo([tuple(C + d * (s * comp) - n * (alt * ventre_desl)) for s in vs],
               [(larg * ventre_esc[0] * f, alt * ventre_esc[1] * f) for f in vf], c(ventre), lados=6, nome='ventre')

    # pescoço e cabeça
    pa_ = math.radians(pesc_ang)
    u = Vector((0, -math.cos(pa_), math.sin(pa_)))
    F = C + d * (comp * 0.4) + n * (alt * 0.2)
    if pescoco > 0:
        pr = pesc_r or cab_r * 0.6
        H = F + u * pescoco
        L.tubo([tuple(F - u * (pr * 0.8)), tuple(F + u * (pescoco * 0.5)), tuple(H)], [pr, pr * 0.85, pr * 0.8],
               c(pesc_cor or dorso), lados=6, nome='pescoco')
    else:
        H = F + u * (cab_r * 0.55)
    G['H'] = H
    L.esfera(cab_r, tuple(H), c(cabeca), escala=cab_esc, sub=cab_sub, nome='cabeca')

    # bico
    if bico:
        _bico(G, bico)

    # olhos
    o = olho or {}
    p, _ = ponto_cabeca(G, o.get('az', 62), o.get('el', 18), k=0.93)
    if o.get('anel'):
        mancha_cabeca(G, o.get('az', 62), o.get('el', 18), (o.get('anel_r', 0.32),) * 2 + (0.08,), o['anel'])
        p, _ = ponto_cabeca(G, o.get('az', 62), o.get('el', 18), k=1.0)
    L.olhos(tuple(p), cab_r * o.get('r', 0.16), c(o.get('cor', 'olho')))
    G['olho'] = (o.get('az', 62), o.get('el', 18), cab_r * o.get('r', 0.16), c(o.get('cor', 'olho')), o.get('iris'))
    if o.get('iris'):
        p2, _ = ponto_cabeca(G, o.get('az', 62), o.get('el', 18), k=1.05)
        L.olhos(tuple(p2), cab_r * o.get('r', 0.16) * 0.55, c('olho'))

    # asas dobradas
    if asa:
        _asa_dobrada(G, asa)

    # cauda
    if cauda:
        R = C + tr * (comp * 0.42) + n * (alt * cauda.get('desl', 0.1))
        _cauda(G, R, cauda, cauda.get('ang', incl + 10))

    # pernas
    if pernas:
        pa = pernas.get('alt', alt * 0.6)
        rp = pernas.get('r', larg * 0.09)
        cor = c(pernas.get('cor', 'pata'))
        xa = larg * pernas.get('afast', 0.4)
        s_l = pernas.get('s', 0.05)
        pe = pernas.get('pe', larg * 0.6)
        for sx in (1, -1):
            topo = C + tr * (s_l * comp) - n * (alt * 0.55)
            topo = Vector((sx * xa, topo.y, topo.z))
            fim = Vector((sx * xa, topo.y + pernas.get('y_pe', 0.0), z0 + rp * 0.5))
            dobra = pernas.get('dobra')
            if dobra:   # joelho visível (garças, socó): ponto do meio recuado
                meio = (topo + fim) / 2 + Vector((0, dobra, 0))
                L.tubo([tuple(topo + Vector((0, 0, rp))), tuple(meio), tuple(fim)], [rp * 1.1, rp, rp], cor,
                       lados=4, nome='perna')
            else:
                L.cano(tuple(topo + Vector((0, 0, rp * 2))), tuple(fim), rp, cor, lados=4, nome='perna')
            L.mancha((sx * xa, fim.y - pe * 0.35, z0 + pe * 0.1), (pe * 0.42, pe * 0.75, pe * 0.13), cor, nome='pe')
        G['pernas_x'] = xa
    return G


def ponto_cabeca(G, az, el, k=0.96):
    """Ponto na cabeça elíptica: az = graus a partir da frente (-Y) para o lado +X, el = elevação (graus)."""
    za, ze = math.radians(az), math.radians(el)
    v = Vector((math.sin(za) * math.cos(ze), -math.cos(za) * math.cos(ze), math.sin(ze)))
    sx, sy, sz = G['cab_esc']
    r = G['cab_r']
    p = G['H'] + Vector((v.x * sx, v.y * sy, v.z * sz)) * (r * k)
    nrm = Vector((v.x / sx, v.y / sy, v.z / sz)).normalized()
    return p, nrm


def mancha_cabeca(G, az, el, tam, cor, par=True, k=0.97, ao_longo=(0, -1, 0)):
    """Mancha na cabeça (tam em frações do raio da cabeça: largura, comprimento ao longo, espessura)."""
    r = G['cab_r']
    t = tuple(f * r for f in tam)
    for s in ((1, -1) if par and abs(az) > 1 else (1,)):
        p, nrm = ponto_cabeca(G, az * s, el, k)
        mancha_em(p, nrm, ao_longo, t, cor)


def mancha_corpo(G, ang, s, tam, cor, par=True, k=0.98, desl=0.0):
    """Mancha no tronco: ang = graus (0 = flanco +X, 90 = dorso, -90 = ventre), s = posição ao longo do eixo
    (fração de comp, + para a frente). tam em frações de larg (largura, comprimento, espessura)."""
    C, d, n = G['C'], G['d'], G['n']
    rx, rz = G['larg'], G['alt']
    t = tuple(f * rx for f in tam)
    a = math.radians(ang)
    for sx in ((1, -1) if par and abs(math.cos(a)) > 0.05 else (1,)):
        e1 = Vector((sx, 0, 0))
        f = _raio_tronco(s)
        p =C + d * (s * G['comp']) + e1 * (rx * f * math.cos(a) * k) + n * (rz * f * math.sin(a) * k + desl)
        nrm = e1 * (math.cos(a) / rx) + n * (math.sin(a) / rz)
        mancha_em(p, nrm, d, t, cor)


def _raio_tronco(s):
    """Fração do raio do tronco na posição s (mesmo perfil de `ave`)."""
    ss = [-0.5, -0.32, 0.0, 0.3, 0.5]
    fr = [0.3, 0.8, 1.0, 0.9, 0.55]
    s = max(-0.5, min(0.5, s))
    for i in range(4):
        if ss[i] <= s <= ss[i + 1]:
            t = (s - ss[i]) / (ss[i + 1] - ss[i])
            return fr[i] + (fr[i + 1] - fr[i]) * t
    return 1.0


def _bico(G, b):
    r = b.get('r', G['cab_r'] * 0.25)
    cmp_ = b.get('comp', G['cab_r'])
    h = b.get('alt', 1.0)
    ang = math.radians(b.get('ang', 0))
    curva = math.radians(b.get('curva', 0))
    base, _ = ponto_cabeca(G, 0, b.get('el', -8), k=0.85)
    d1 = Vector((0, -math.cos(ang), -math.sin(ang)))
    d2 = Vector((0, -math.cos(ang + curva), -math.sin(ang + curva)))
    meio = base + d1 * (cmp_ * 0.5)
    ponta = meio + d2 * (cmp_ * 0.5)
    L.tubo([tuple(base - d1 * (r * 0.4)), tuple(meio), tuple(ponta)], [(r * b.get('larg', 1.0), r * h),
           (r * 0.62 * b.get('larg', 1.0), r * 0.62 * h), 0], c(b.get('cor', 'bico_claro')), lados=4, nome='bico')
    if b.get('mand'):
        dm = Vector((0, -math.cos(ang * 0.6 + 0.15), -math.sin(ang * 0.6 + 0.15)))
        p0 = base - Vector((0, 0, r * h * 0.55))
        L.cano(tuple(p0), tuple(p0 + dm * (cmp_ * b.get('mand_comp', 0.5))), r * 0.7, c(b['mand']), lados=4, r2=0,
               nome='mandibula')
    G['bico_base'] = base
    G['bico_ponta'] = ponta
    G['bico_d'] = d1


def _lamina_asa(cont, e, cor, G, nome):
    """Lâmina da asa dobrada nos dois lados: inclinada para dentro no alto (fi) e convergindo para trás (gama),
    no referencial do tronco (depois gira com a inclinação do corpo)."""
    P, xw, gama, fi = G['asa_ref']
    for s in (1, -1):
        ob = L.lamina(cont, e, c(cor), nome=nome)
        m = (Matrix.Translation((xw * s, P.y, P.z)) @ Matrix.Rotation(math.radians(-G['incl']), 4, 'X') @
             Matrix.Rotation(math.radians(gama * s), 4, 'Z') @ Matrix.Rotation(math.radians(fi * s), 4, 'Y'))
        ob.data.transform(m)


def _asa_dobrada(G, a):
    comp, alt, larg = G['comp'], G['alt'], G['larg']
    rz = alt * a.get('alt', 1.0)
    tipu = 0.5 * comp + a.get('extra', 0.2) * comp
    u0 = -0.32 * comp + a.get('ombro', 0.0) * comp
    cont = [(u0, 0.48 * rz), (0.1 * comp, 0.6 * rz), (tipu, 0.1 * rz), (0.25 * comp, -0.32 * rz),
            (u0 + 0.12 * comp, -0.42 * rz)]
    e = larg * 0.08
    P = G['C'] + G['n'] * (alt * a.get('desl', 0.08))
    gama = a.get('gama', math.degrees(math.atan2(larg * 0.45, comp)))
    G['asa_ref'] = (P, larg * a.get('x', 0.9), gama, a.get('fi', -14))
    _lamina_asa(cont, e, a.get('cor', 'cinza'), G, 'asa')
    if a.get('ponta'):
        reg = recortar(cont, 0, a.get('ponta_ini', 0.3) * comp)
        if len(reg) >= 3:
            _lamina_asa(reg, e * 1.7, a['ponta'], G, 'asa_ponta')
    for faixa in a.get('faixas', []):   # (u1, u2, cor) em frações de comp a partir do centro
        reg = recortar(recortar(cont, 0, faixa[0] * comp), 0, faixa[1] * comp, maior=False)
        if len(reg) >= 3:
            _lamina_asa(reg, e * 2.1, faixa[2], G, 'asa_faixa')
    G['asa'] = (cont, e)


def faixa_dobrada(G, poli, cor, esp=2.4):
    """Polígono extra (u, v) no plano da asa dobrada (u: para trás a partir do centro, v: para cima), mais
    grosso que a asa: coberteiras, espelhos, barras."""
    cont, e = G['asa']
    _lamina_asa(poli, e * esp, cor, G, 'asa_marca')


def _cauda(G, R, k, ang):
    cc = k.get('comp', G['comp'] * 0.5)
    wr = k.get('larg', G['larg'] * 0.5)
    wt = k.get('ponta', wr * 1.1)
    perfil = _cauda_perfil(k.get('forma', 'reta'), cc, wr, wt)
    e = k.get('esp', G['alt'] * 0.09)
    rot = (-ang, 0, 0)
    L.prisma(perfil, e, tuple(R), c(k.get('cor', 'cinza')), eixo='Z', rot=rot, nome='cauda')
    if k.get('cor_ponta'):
        reg = recortar(perfil, 1, cc * k.get('frac_ponta', 0.7))
        if len(reg) >= 3:
            L.prisma(reg, e * 1.6, tuple(R), c(k['cor_ponta']), eixo='Z', rot=rot, nome='cauda_ponta')
    if k.get('cor_base'):
        reg = recortar(perfil, 1, cc * k.get('frac_base', 0.5), maior=False)
        if len(reg) >= 3:
            L.prisma(reg, e * 1.6, tuple(R), c(k['cor_base']), eixo='Z', rot=rot, nome='cauda_base')
    G['cauda'] = (R, ang, cc, perfil, e)


def crista(G, cor, comp, alt, pontas=3, ang=0.0, esp=None, frente=-0.3, el=None):
    """Crista fina (lâmina em X) no alto da cabeça, para trás e para cima. comp/alt em frações do raio."""
    r = G['cab_r']
    cont = [(frente * r, 0.0)]
    for i in range(1, pontas + 1):
        f = i / pontas
        cont.append(((frente + (comp - frente) * f) * r, alt * r * (0.55 + 0.45 * f)))
        if i < pontas:
            cont.append(((frente + (comp - frente) * (f + 0.5 / pontas)) * r, alt * r * 0.35 * (0.6 + f)))
    cont.append((comp * r * 0.6, -0.15 * r))
    p, _ = ponto_cabeca(G, 0, 90 if el is None else el, k=0.8)
    L.lamina(cont, esp or r * 0.25, c(cor), pos=tuple(p), rot=(-ang, 0, 0), nome='crista')


# --- em voo ---------------------------------------------------------------------------------------------------

def ave_voo(comp, larg, alt, env, corda, dorso='cinza', ventre=None, cabeca=None, cab_r=None,
            cab_esc=(0.9, 1.15, 0.9), pescoco=0.0, bico=None, asa_cor=None, pulso=0.42, pulso_avanco=0.1,
            recuo=0.6, estreita=0.7, diedro=4.0, cauda=None, olho=None, lados=8):
    """
    Ave marinha em voo, asas abertas. env = meia-envergadura (do centro à ponta); corda = largura da asa na raiz.
    pulso = posição do pulso (fração de env), pulso_avanco = quanto o pulso avança (fração da corda), recuo = quanto
    a ponta fica para trás do centro da raiz (fração da corda), estreita = corda no pulso (fração).
    """
    cab_r = cab_r or alt * 0.7
    cabeca = cabeca or dorso
    C = Vector((0, 0, 0))
    d = Vector((0, -1, 0))
    n = Vector((0, 0, 1))
    G = {'comp': comp, 'larg': larg, 'alt': alt, 'd': d, 'n': n, 'incl': 0, 'cab_r': cab_r, 'cab_esc': cab_esc,
         'C': C}
    ss = [-0.5, -0.32, 0.0, 0.3, 0.5]
    fr = [0.3, 0.78, 1.0, 0.88, 0.6]
    L.tubo([(0, -s * comp, 0) for s in ss], [(larg * f, alt * f) for f in fr], c(dorso), lados=lados, nome='tronco')
    if ventre:
        L.tubo([(0, -s * comp, -alt * 0.35) for s in (-0.36, 0.0, 0.34)],
               [(larg * 0.82 * f, alt * 0.62 * f) for f in (0.6, 1.0, 0.8)], c(ventre), lados=6, nome='ventre')
    F = Vector((0, -comp * 0.45, alt * 0.12))
    H = F + Vector((0, -(pescoco + cab_r * 0.6), cab_r * 0.15))
    if pescoco > 0:
        L.tubo([tuple(F), tuple(H)], [alt * 0.55, cab_r * 0.7], c(cabeca), lados=6, nome='pescoco')
    G['H'] = H
    L.esfera(cab_r, tuple(H), c(cabeca), escala=cab_esc, sub=2, nome='cabeca')
    if bico:
        _bico(G, bico)
    o = olho or {}
    if o.get('anel'):
        mancha_cabeca(G, o.get('az', 60), o.get('el', 18), (o.get('anel_r', 0.32),) * 2 + (0.08,), o['anel'])
    p, _ = ponto_cabeca(G, o.get('az', 60), o.get('el', 18), k=0.95 if not o.get('anel') else 1.0)
    L.olhos(tuple(p), cab_r * o.get('r', 0.14), c(o.get('cor', 'olho')))

    # asas
    yb = -comp * 0.06
    x0 = larg * 0.3
    xw = env * pulso
    borda = {
        'lead': [(x0, yb - corda * 0.5), (xw, yb - corda * (0.5 + pulso_avanco)), (env, yb + corda * recuo)],
        'trail': [(x0, yb + corda * 0.5), (xw, yb - corda * (0.5 + pulso_avanco) + corda * estreita),
                  (env, yb + corda * recuo)],
    }
    G.update({'env': env, 'corda': corda, 'borda': borda, 'x0': x0, 'xw': xw, 'yb': yb, 'diedro': diedro,
              'e_asa': alt * 0.12, 'z_asa': alt * 0.25})
    contorno = borda['lead'] + list(reversed(borda['trail'][:-1]))
    _placa_asa(G, contorno, asa_cor or dorso, 1.0)
    if cauda:
        _cauda(G, Vector((0, comp * 0.42, alt * 0.05)), cauda, cauda.get('ang', 4))
    return G


def _placa_asa(G, contorno, cor, esp):
    """Prisma fino no plano da asa direita e o espelho na esquerda, com diedro."""
    x0 = G['x0']
    e = G['e_asa'] * esp
    for s in (1, -1):
        perfil = [((x - x0) * s, y) for (x, y) in contorno]
        if s < 0:
            perfil = list(reversed(perfil))
        L.prisma(perfil, e, (x0 * s, 0, G['z_asa']), c(cor), eixo='Z', rot=(0, -G['diedro'] * s, 0), nome='asa')


def _y_borda(pts, x):
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if xa - 1e-9 <= x <= xb + 1e-9:
            t = 0 if xb == xa else (x - xa) / (xb - xa)
            return ya + (yb - ya) * t
    return pts[-1][1] if x > pts[-1][0] else pts[0][1]


def faixa_asa(G, x1, x2, v1=0.0, v2=1.0, cor='preto', esp=1.5):
    """Faixa na asa aberta entre x1 e x2 (frações da meia-envergadura, 0 = raiz) e entre v1 e v2 da corda
    (0 = bordo de ataque, 1 = bordo de fuga)."""
    env, x0 = G['env'], G['x0']
    xa, xb = max(x0, x1 * env), min(env, x2 * env)
    xs = [xa] + [x for x in (G['xw'],) if xa < x < xb] + [xb]
    lead, trail = G['borda']['lead'], G['borda']['trail']

    def pt(x, v):
        yl, yt = _y_borda(lead, x), _y_borda(trail, x)
        return (x, yl + (yt - yl) * v)
    poli = _limpar([pt(x, v1) for x in xs] + [pt(x, v2) for x in reversed(xs)])
    if len(poli) >= 3:
        _placa_asa(G, poli, cor, esp)


# --- atalhos por plano de corpo (T = comprimento total da ave; kw sobrescreve qualquer argumento de `ave`) ---

def _mesclar(base, kw):
    for k, v in kw.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k] = dict(base[k], **v)
        else:
            base[k] = v
    return base


def papagaio(T, dorso, cauda_frac=0.4, cauda_forma='cunha', **kw):
    """Papagaio, arara, tiriba ou periquito pousado num galho, ereto, bico curvo e alto, pés zigodáctilos."""
    comp = T * (1 - cauda_frac) * 0.72
    base = dict(comp=comp, larg=comp * 0.31, alt=comp * 0.33, incl=55, dorso=dorso, cabeca=dorso, cab_r=comp * 0.21,
                bico=dict(comp=comp * 0.21, r=comp * 0.11, ang=30, curva=85, cor='bico_claro', mand='bico_claro',
                          el=-12),
                olho=dict(r=0.15),
                asa=dict(cor=dorso, extra=0.18, ponta_ini=0.12),
                cauda=dict(comp=T * cauda_frac * 0.95, larg=comp * 0.12, ponta=comp * 0.14, forma=cauda_forma,
                           cor=dorso),
                pernas=dict(alt=comp * 0.13, r=comp * 0.035, cor='cinza', pe=comp * 0.16), apoio='galho')
    return ave(**_mesclar(base, kw))


def rapina(T, dorso, cauda_frac=0.38, **kw):
    """Gavião, harpia ou coruja pousada num galho: corpo ereto, bico curto em gancho, coxas emplumadas."""
    comp = T * (1 - cauda_frac) * 0.7
    base = dict(comp=comp, larg=comp * 0.3, alt=comp * 0.31, incl=58, dorso=dorso, cabeca=dorso, cab_r=comp * 0.2,
                bico=dict(comp=comp * 0.15, r=comp * 0.05, ang=10, curva=95, cor='preto', el=-5),
                olho=dict(r=0.17, az=55, el=15),
                asa=dict(cor=dorso, extra=0.28, ponta_ini=0.2),
                cauda=dict(comp=T * cauda_frac, larg=comp * 0.12, ponta=comp * 0.16, forma='reta', cor=dorso),
                pernas=dict(alt=comp * 0.2, r=comp * 0.045, cor='amarelo_ouro', pe=comp * 0.28, afast=0.35),
                apoio='galho')
    return ave(**_mesclar(base, kw))


def calcas(G, cor, comp_frac=0.55, r=None):
    """Coxas emplumadas (calças) cobrindo o alto das pernas das rapinas e corujas."""
    C, n, d = G['C'], G['n'], G['d']
    xa = G.get('pernas_x', G['larg'] * 0.35)
    r = r or G['larg'] * 0.32
    for s in (1, -1):
        topo = C - n * (G['alt'] * 0.4) - d * (0.05 * G['comp'])
        topo = Vector((s * xa, topo.y, topo.z))
        fim = Vector((s * xa, topo.y, G['z0'] + (topo.z - G['z0']) * (1 - comp_frac)))
        L.tubo([tuple(topo), tuple((topo + fim) / 2), tuple(fim)], [r, r * 0.9, r * 0.6], c(cor), lados=5,
               nome='calca')


def cracideo(T, dorso, cauda_frac=0.42, **kw):
    """Mutum ou jacu em pé no chão: corpo de galinha, pescoço fino, cauda longa e larga caída, pernas fortes."""
    comp = T * (1 - cauda_frac) * 0.62
    base = dict(comp=comp, larg=comp * 0.3, alt=comp * 0.32, incl=18, dorso=dorso, cabeca=dorso, cab_r=comp * 0.14,
                cab_esc=(0.9, 1.25, 0.95), pescoco=comp * 0.38, pesc_ang=72, pesc_r=comp * 0.075,
                bico=dict(comp=comp * 0.12, r=comp * 0.04, ang=15, curva=30, cor='cinza'),
                olho=dict(r=0.18),
                asa=dict(cor=dorso, extra=0.05, ponta_ini=0.15),
                cauda=dict(comp=T * cauda_frac, larg=comp * 0.15, ponta=comp * 0.26, forma='leque', cor=dorso,
                           ang=22),
                pernas=dict(alt=comp * 0.42, r=comp * 0.03, cor='cinza', pe=comp * 0.22))
    return ave(**_mesclar(base, kw))


def barbela(G, cor, comp=0.9, larg=0.35):
    """Barbela pendente na garganta (jacus): lâmina vermelha sob o bico."""
    p, _ = ponto_cabeca(G, 0, -55, k=0.85)
    r = G['cab_r']
    L.lamina([(-0.25 * r, 0), (0.35 * r, 0.05 * r), (0.2 * r, -comp * r), (-0.1 * r, -comp * r * 0.8)],
             r * larg, c(cor), pos=tuple(p), nome='barbela')


def limicola(T, dorso, bico_comp=0.25, **kw):
    """Maçarico em pé no chão: corpo horizontal, pernas finas, bico reto fino, asas até a ponta da cauda."""
    comp = T * 0.52
    base = dict(comp=comp, larg=comp * 0.3, alt=comp * 0.3, incl=8, dorso=dorso, cabeca=dorso, cab_r=comp * 0.19,
                pescoco=comp * 0.1, pesc_ang=55, ventre='branco', ventre_esc=(0.9, 0.7), ventre_desl=0.35,
                bico=dict(comp=T * bico_comp, r=comp * 0.035, ang=8, cor='preto'),
                olho=dict(r=0.16),
                asa=dict(cor=dorso, extra=0.2, ponta_ini=0.25),
                cauda=dict(comp=T * 0.12, larg=comp * 0.12, ponta=comp * 0.12, forma='reta', cor=dorso, ang=12),
                pernas=dict(alt=comp * 0.45, r=comp * 0.022, cor='preto', pe=comp * 0.3, s=0.0))
    return ave(**_mesclar(base, kw))


def trinta_reis(T, bico_cor, pes_cor='preto', **kw):
    """Trinta-réis em pé: branco, dorso cinza-pérola, boné preto, asas longas além da cauda bifurcada."""
    comp = T * 0.45
    base = dict(comp=comp, larg=comp * 0.26, alt=comp * 0.27, incl=10, dorso='perola', ventre='branco',
                ventre_esc=(0.95, 0.75), ventre_desl=0.3, cabeca='branco', cab_r=comp * 0.19, pescoco=comp * 0.12,
                pesc_ang=55, bico=dict(comp=T * 0.17, r=comp * 0.045, ang=8, cor=bico_cor), olho=dict(r=0.15),
                asa=dict(cor='perola', extra=0.75, ponta_ini=0.6, ponta='cinza'),
                cauda=dict(comp=T * 0.3, larg=comp * 0.1, ponta=comp * 0.16, forma='bifurcada', cor='branco', ang=8),
                pernas=dict(alt=comp * 0.13, r=comp * 0.025, cor=pes_cor, pe=comp * 0.2, s=0.05))
    G = ave(**_mesclar(base, kw))
    capuz(G, 'preto', dy=0.06, dz=0.24)          # boné preto até a altura dos olhos
    return G


def tubinare_pousado(T, dorso, **kw):
    """Pardela ou grazina pousada no chão: corpo horizontal, pernas curtas, asas longas, bico tubular de ponta curva."""
    comp = T * 0.5
    base = dict(comp=comp, larg=comp * 0.28, alt=comp * 0.28, incl=16, dorso=dorso, cabeca=dorso, cab_r=comp * 0.2,
                pescoco=comp * 0.08, pesc_ang=50, ventre_desl=0.22, ventre_esc=(1.0, 0.85),
                bico=dict(comp=T * 0.11, r=comp * 0.045, ang=4, curva=40, cor='preto'), olho=dict(r=0.14),
                asa=dict(cor=dorso, extra=0.45, ponta_ini=0.5),
                cauda=dict(comp=T * 0.22, larg=comp * 0.12, ponta=comp * 0.12, forma='cunha', cor=dorso, ang=4),
                pernas=dict(alt=comp * 0.14, r=comp * 0.03, cor='pele_rosa', pe=comp * 0.28, s=-0.1))
    return ave(**_mesclar(base, kw))


def beija_flor(T, dorso, bico_comp=0.25, **kw):
    """Beija-flor pousado num raminho: corpo pequeno, bico longo e fino, asas compridas, pés minúsculos."""
    comp = T * 0.42
    base = dict(comp=comp, larg=comp * 0.27, alt=comp * 0.28, incl=35, dorso=dorso, cabeca=dorso, cab_r=comp * 0.22,
                bico=dict(comp=T * bico_comp, r=comp * 0.03, ang=8, cor='preto'), olho=dict(r=0.16),
                asa=dict(cor='grafite', extra=0.55, ponta_ini=0.3, alt=0.8),
                cauda=dict(comp=T * 0.3, larg=comp * 0.1, ponta=comp * 0.16, forma='reta', cor=dorso, ang=45),
                pernas=dict(alt=comp * 0.06, r=comp * 0.025, cor='preto', pe=comp * 0.14),
                apoio='galho', apoio_r=comp * 0.05, apoio_comp=comp * 1.4)
    return ave(**_mesclar(base, kw))


def placa_asa(G, poli, cor, esp=1.5):
    """Polígono (x, y) livre no plano da asa aberta direita (espelhado na esquerda): barras diagonais etc."""
    _placa_asa(G, poli, cor, esp)


def faixa_cauda(G, f1, f2, cor, esp=1.6):
    """Faixa transversal na cauda entre as frações f1 e f2 do comprimento."""
    R, ang, cc, perfil, e = G['cauda']
    reg = recortar(recortar(perfil, 1, cc * f1), 1, cc * f2, maior=False)
    if len(reg) >= 3:
        L.prisma(reg, e * esp, tuple(R), c(cor), eixo='Z', rot=(-ang, 0, 0), nome='cauda_faixa')


def flamula(G, comp, cor='branco', larg=None, abertura=4.0):
    """Par de penas centrais muito longas e finas saindo da cauda (rabos-de-palha, trinta-réis-róseo)."""
    R, ang, cc, perfil, e = G['cauda']
    w = larg or G['larg'] * 0.09
    for s in (1, -1):
        perfil2 = [(-w, 0), (w, 0), (w * 0.4, comp), (-w * 0.4, comp)]
        L.prisma(perfil2, e * 0.9, tuple(R), c(cor), eixo='Z', rot=(-ang, 0, abertura * s), nome='flamula')


def olhos_por_cima(G, k=1.04):
    """Redesenha os olhos um pouco para fora, depois de manchas que cobrem a região do olho."""
    az, el, r, cor, iris = G['olho']
    p, _ = ponto_cabeca(G, az, el, k=k)
    L.olhos(tuple(p), r, cor)
    if iris:
        p2, _ = ponto_cabeca(G, az, el, k=k + 0.1)
        L.olhos(tuple(p2), r * 0.55, c('olho'))


def capuz(G, cor, dy=0.0, dz=0.2, esc=1.0, sub=2):
    """Boné/coroa/capuz: cópia da cabeça deslocada (dy para trás, dz para cima, em raios) que aflora só no alto."""
    r = G['cab_r']
    p = G['H'] + Vector((0, dy * r, dz * r))
    sx, sy, sz = G['cab_esc']
    L.esfera(r * esc, tuple(p), c(cor), escala=(sx, sy, sz), sub=sub, nome='capuz')
