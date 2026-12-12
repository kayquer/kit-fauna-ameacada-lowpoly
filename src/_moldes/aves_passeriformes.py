"""
Moldes dos passeriformes (passarinhos) do kit: um corpo paramétrico de passarinho pousado num galhinho, no chão
ou agarrado a um tronco, com cores por região da plumagem e ganchos para as marcas de campo de cada espécie.

    from _moldes import aves_passeriformes as M
    ctx = M.passarinho(cores={...}, bico=dict(...), cauda=dict(...), corpo_extra=fn, cabeca_extra=fn)

Referencial do corpo ("horizontal"): o corpo é montado deitado, peito em -Y e uropígio em +Y, centro na origem; as
peças do corpo (tronco, ventre, peito, asas, cauda e o que `corpo_extra` criar) são inclinadas juntas pela
`inclinacao` (graus; 0 = horizontal, 60 = bem ereto). A cabeça não gira com o corpo: fica nivelada no pescoço,
e `cabeca_extra` trabalha em coordenadas do mundo a partir de ctx['H'] (centro) e ctx['cr'] (raio).
"""
import math
import random

from mathutils import Matrix, Vector

import lib as L

L.PALETA.update({
    'aves_passeriformes_canela': '#cf8a4e',          # ventre canela dos caboclinhos
    'aves_passeriformes_castanho': '#8e3b1f',        # castanho-avermelhado
    'aves_passeriformes_ocre': '#d9a441',
    'aves_passeriformes_chumbo': '#58616b',          # cinza-chumbo das choquinhas
    'aves_passeriformes_cinza_caboclinho': '#848c95',
    'aves_passeriformes_oliva': '#7c7a3f',           # oliva-pardo das costas
    'aves_passeriformes_oliva_amarelo': '#aaa83e',
    'aves_passeriformes_pardo': '#8d6c48',           # pardo de joão-de-barro
    'aves_passeriformes_pardo_claro': '#c7ab82',
    'aves_passeriformes_ruivo': '#cd5d22',
    'aves_passeriformes_purpura': '#3a1838',         # anambé-de-asa-branca
    'aves_passeriformes_turquesa': '#38c4b0',
    'aves_passeriformes_azul_violeta': '#3d43b0',
    'aves_passeriformes_bico_rosado': '#d99a86',
    'aves_passeriformes_bico_cinza': '#7d8792',
    'aves_passeriformes_olho_claro': '#f1e7a8',
    'aves_passeriformes_azul_crejoa': '#2a6fd0',     # azul-cobalto brilhante do crejoá
    'aves_passeriformes_roxo_crejoa': '#6b2a7a',     # garganta e cinta roxas do crejoá
    'aves_passeriformes_bico_marfim': '#efe4c4',     # bico enorme do bicudo
})


def _rx(graus):
    return Matrix.Rotation(math.radians(graus), 4, 'X')


def _marco():
    return len(L._objetos)


def _transformar(desde, m):
    """Aplica a matriz `m` à malha das peças criadas desde o marco (todas nascem com matriz identidade)."""
    for ob in L._objetos[desde:]:
        ob.data.transform(m)


# perfil do tronco no referencial horizontal: (y, z, rx, rz)
_PERFIL = [(-0.25, 0.02, 0.085, 0.085), (-0.16, 0.0, 0.14, 0.14), (-0.02, -0.01, 0.15, 0.145),
           (0.12, 0.0, 0.12, 0.11), (0.23, 0.03, 0.05, 0.05)]


def _raio_corpo(ctx, y):
    """Seção (z_centro, rx, rz) do tronco na posição y (interpolada no perfil)."""
    cy, cx, cz = ctx['cy'], ctx['cx'], ctx['cz']
    pts = [(p[0] * cy, p[1] * cz, p[2] * cx, p[3] * cz) for p in _PERFIL]
    if y <= pts[0][0]:
        return pts[0][1:]
    for a, b in zip(pts, pts[1:]):
        if a[0] <= y <= b[0]:
            t = (y - a[0]) / (b[0] - a[0])
            return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
    return pts[-1][1:]


def superficie(ctx, ang, y, folga=0.0):
    """Ponto na pele do corpo (referencial horizontal) no ângulo `ang` (0 = lado +X, 90 = dorso, 270 = barriga)
    e na posição y. Devolve (pos, rot) para uma `mancha` deitada na pele. Use dentro de `corpo_extra`."""
    zc, rx, rz = _raio_corpo(ctx, y)
    a = math.radians(ang)
    r1 = Vector((rx * math.cos(a), 0, rz * math.sin(a)))
    if math.sin(a) < 0.3:   # metade de baixo: o ventre/peito ficam um pouco para fora
        r2 = Vector((rx * 0.97 * math.cos(a), 0, -0.045 * ctx['cz'] + rz * 0.9 * math.sin(a)))
        r1 = r2 if r2.length > r1.length else r1
    n = r1.normalized()
    p = Vector((0, y, zc)) + r1 + n * folga
    return tuple(p), (0, 90 - ang, 0)


def mancha_corpo(ctx, ang, y, tam, cor, espelhar=True):
    """Mancha na pele do corpo (dos dois lados se espelhar). tam = (largura, comprimento, espessura)."""
    angs = (ang, 180 - ang) if espelhar and 0 < abs(math.cos(math.radians(ang))) else (ang,)
    for a in angs:
        pos, rot = superficie(ctx, a, y)
        L.mancha(pos, tam, cor, rot=rot)


def estrias_corpo(ctx, cor, n, y0, y1, ang0, ang1, tam=(0.012, 0.035, 0.008), semente=1):
    """Estrias (riscos) espalhadas no corpo, espelhadas nos dois lados: peitos e costas rajados."""
    rnd = random.Random(semente)
    for _ in range(n):
        ang, y = rnd.uniform(ang0, ang1), rnd.uniform(y0, y1)
        mancha_corpo(ctx, ang, y, tam, cor)


def babador(ctx, cor, larg=0.08, alt=0.09, z=0.0, folga=0.0):
    """Babador na frente do peito (logo abaixo da cabeça), virado para -Y. Use dentro de `corpo_extra`."""
    cy, cx, cz = ctx['cy'], ctx['cx'], ctx['cz']
    L.mancha((0, -0.25 * cy - 0.012 - folga, z * cz), (larg * cx, alt * cz, 0.035), cor, rot=(90, 0, 0))


# --- cabeça ---------------------------------------------------------------------------------------------------

def na_cabeca(ctx, ang, dy, tam, cor, espelhar=True, elev=None):
    """Mancha na cabeça: `ang` é o ângulo de elevação na seção (0 = lado, 90 = alto da cabeça, -90 = queixo),
    dy a posição em Y relativa ao centro (em raios da cabeça, negativo = para o bico)."""
    hx, hy, hz = ctx['H']
    cr, (ex, ey, ez) = ctx['cr'], ctx['esc_cabeca']
    f = max(0.0, 1 - (dy / ey) ** 2) ** 0.5
    rx, rz = cr * ex * f * 0.9, cr * ez * f * 0.9
    angs = (ang, 180 - ang) if espelhar and abs(math.cos(math.radians(ang))) > 1e-3 else (ang,)
    for a in angs:
        r = math.radians(a)
        pos = (hx + rx * math.cos(r), hy + dy * cr, hz + rz * math.sin(r))
        L.mancha(pos, tuple(t * cr for t in tam), cor, rot=(0, 90 - a, 0))


def mascara(ctx, cor, alt=0.38, comp=0.6, dy=-0.1, ang=12):
    """Faixa escura atravessando o olho (máscara)."""
    na_cabeca(ctx, ang, dy, (alt, comp, 0.2), cor)


def sobrancelha(ctx, cor, ang=40, dy=0.1, comp=0.6, larg=0.14):
    """Listra clara (ou escura) acima do olho, indo para a nuca."""
    na_cabeca(ctx, ang, dy, (larg, comp, 0.2), cor)


def coroa(ctx, cor, comp=0.75, larg=0.55, dy=0.0, alto=1.0):
    """Boné: cúpula baixa cobrindo o alto da cabeça (larg 0.55 e comp 0.8 = boné inteiro; larg menor = listra)."""
    hx, hy, hz = ctx['H']
    cr, (ex, ey, ez) = ctx['cr'], ctx['esc_cabeca']
    fx, fy = min(1.0, larg / 0.55), min(1.0, comp / 0.8)
    L.cupula(cr * 1.03, (hx, hy + dy * cr, hz + cr * ez * 0.22), cor, lados=6, aneis=2,
             escala=(ex * fx, ey * fy, ez * 0.82 * alto), nome='bone')


def garganta(ctx, cor, larg=0.5, comp=0.42, alt=0.3, desce=0.0):
    """Babador/papo sob o bico (pode descer pelo peito com `desce`, em raios da cabeça)."""
    hx, hy, hz = ctx['H']
    cr = ctx['cr']
    L.mancha((hx, hy - 0.45 * cr, hz - 0.48 * cr - desce * cr * 0.5), (larg * cr, comp * cr, (alt + desce * 0.5) * cr),
             cor, rot=(-35, 0, 0))


def crista(ctx, cor, comp=0.9, alt=0.9, larg=0.28, para_tras=0.6):
    """Topete pontudo (lâmina) saindo do alto da cabeça, inclinado para trás."""
    hx, hy, hz = ctx['H']
    cr, ez = ctx['cr'], ctx['esc_cabeca'][2]
    base = hz + cr * ez * 0.55
    L.lamina([(-0.55 * cr, 0), (0.45 * cr, 0), (0.45 * cr + para_tras * comp * cr, alt * cr),
              (0.1 * cr + para_tras * comp * cr * 0.6, alt * cr * 0.85)], larg * cr, cor, pos=(hx, hy, base))


def anel_olho(ctx, cor, r=0.25):
    """Anel claro em volta do olho (desenhado atrás do olho)."""
    ox, oy, oz = ctx['olho']
    L.par(L.mancha, (ox - 0.02 * ctx['cr'], oy, oz), (r * ctx['cr'] * 0.35, r * ctx['cr'], r * ctx['cr']), cor)


# --- peças ----------------------------------------------------------------------------------------------------

def _bico(base, comp, r, curva, angulo, cor, achatado=1.0, gancho=False):
    """Bico: loft de 4 lados que afina até a ponta; `curva` > 0 curva para baixo (arapaçu-beija-flor)."""
    b = Vector(base)
    a = math.radians(angulo)
    d = Vector((0, -math.cos(a), math.sin(a)))
    baixo = Vector((0, 0, -1))
    ts = (0.0, 0.35, 0.7, 1.0)
    pts = [tuple(b + d * comp * t + baixo * (curva * comp * t * t)) for t in ts]
    raios = [(r * achatado, r), (r * 0.8 * achatado, r * 0.72), (r * 0.5 * achatado, r * 0.42), 0]
    L.tubo(pts, raios, cor, lados=4)
    if gancho:   # ponta do bico em gancho (choquinhas, papa-moscas grandes)
        p = Vector(pts[-1])
        L.cano(tuple(p + Vector((0, 0.15 * r, 0.25 * r))), tuple(p + Vector((0, 0.1 * r, -1.2 * r))), r * 0.3, cor,
               lados=3, r2=0)
    return pts


def _cauda(forma, comp, larg, esp, cor):
    """Placa da cauda (vista de cima) em coordenadas locais: raiz em y = 0, ponta em +y."""
    w = larg / 2
    c = comp
    if forma == 'bifurcada':
        perfil = [(-w, 0), (w, 0), (w * 1.5, c), (0, c * 0.72), (-w * 1.5, c)]
    elif forma == 'graduada':     # termina em ponta arredondada (caudas longas)
        perfil = [(-w, 0), (w, 0), (w * 1.25, c * 0.7), (0, c), (-w * 1.25, c * 0.7)]
    elif forma == 'pontuda':      # penas com ponta de espinho (joões, rabudinho)
        perfil = [(-w, 0), (w, 0), (w * 0.9, c * 0.75), (w * 0.25, c * 0.82), (0, c), (-w * 0.25, c * 0.82),
                  (-w * 0.9, c * 0.75)]
    elif forma == 'leque':
        perfil = [(-w, 0), (w, 0), (w * 1.9, c * 0.92), (0, c), (-w * 1.9, c * 0.92)]
    else:                         # 'reta'
        perfil = [(-w, 0), (w, 0), (w * 1.2, c), (-w * 1.2, c)]
    L.prisma(perfil, esp, (0, 0, 0), cor, eixo='Z')


def passarinho(cores, corpo=(1.0, 1.0, 1.0), cabeca=0.12, esc_cabeca=(0.92, 1.05, 0.95), bico=None, cauda=None,
               asa=None, inclinacao=25, pose='galho', perna=0.11, marcas_asa=(), marcas_cauda=(), corpo_extra=None,
               cabeca_extra=None, olho=0.15, cor_olho='olho', galho_cor='madeira', galho=None, peito_ate=1.0):
    """
    Monta um passarinho. cores: dorso, ventre, cabeca, asa, cauda, bico, pata (obrigatórias) e peito (opcional:
    peito/papo diferente do ventre). corpo = (cx largura, cy comprimento, cz altura) multiplicadores do tronco.
    bico = dict(comp, r, curva, angulo, achatado, gancho). cauda = dict(forma, comp, larg, queda) (queda em
    graus em relação ao corpo; positivo = abaixa a ponta). asa = dict(comp, alt).
    marcas_asa: [(y, z, meia_larg_y, meia_alt_z, cor)] no lado de fora das asas (referencial horizontal);
    marcas_cauda: [(x, y, meia_larg_x, meia_comp_y, cor)] em cima da cauda (local da cauda; x espelhado se != 0).
    pose: 'galho' (galhinho em X sob os pés), 'chao', 'tronco' (agarrado a um tronco vertical à frente, -Y),
    'vertical' (agarrado a um talo vertical, como nos brejos). Devolve ctx com posições úteis.
    """
    cx, cy, cz = corpo
    bico = dict(dict(comp=0.09, r=0.025, curva=0.0, angulo=-5, achatado=1.0, gancho=False), **(bico or {}))
    cauda = dict(dict(forma='reta', comp=0.3, larg=0.09, queda=10), **(cauda or {}))
    asa = dict(dict(comp=1.0, alt=1.0), **(asa or {}))
    ctx = dict(cx=cx, cy=cy, cz=cz, cr=cabeca, esc_cabeca=esc_cabeca, cores=cores, peito_ate=peito_ate)

    # --- corpo no referencial horizontal -------------------------------------------------------------------
    m0 = _marco()
    pts = [(0, p[0] * cy, p[1] * cz) for p in _PERFIL]
    L.tubo(pts, [(p[2] * cx, p[3] * cz) for p in _PERFIL], cores['dorso'], lados=8, nome='tronco')
    dz = -0.045 * cz
    rv = [(p[2] * cx * 0.97, p[3] * cz * 0.9) for p in _PERFIL]
    rv[-1] = (0.035 * cx, 0.03 * cz)
    L.tubo([(0, p[1], p[2] + dz) for p in pts], rv, cores['ventre'], lados=6, nome='ventre')
    if cores.get('peito'):
        fp = ctx.get('peito_ate', 1.0)   # até onde o peito desce para trás (1 = meio do corpo)
        L.tubo([(0, -0.255 * cy, dz * 0.5), (0, -0.16 * cy, dz), (0, -0.04 * cy * fp, dz), (0, 0.06 * cy * fp, dz * 1.3)],
               [(0.09 * cx, 0.085 * cz), (0.142 * cx, 0.135 * cz), (0.152 * cx, 0.136 * cz), (0.09 * cx, 0.07 * cz)],
               cores['peito'], lados=8, nome='peito')
    # asas fechadas sobre os flancos, pontas convergindo sobre a cauda
    ca, aa = asa['comp'], asa['alt']
    contorno = [(-0.15 * cy, 0.05 * cz), (-0.1 * cy, 0.1 * cz * aa), (0.04 * cy, 0.115 * cz * aa),
                (0.2 * cy, 0.075 * cz * aa), ((0.2 + 0.13 * ca) * cy, 0.045 * cz), (0.1 * cy, -0.01 * cz),
                (-0.08 * cy, -0.035 * cz)]
    esp = 0.03 * cx
    xw = 0.142 * cx
    for s in (1, -1):
        mw = _marco()
        L.lamina(contorno, esp, cores['asa'], nome='asa')
        for (y, z, ty, tz, cor) in marcas_asa:
            L.mancha((s * (esp / 2), y * cy, z * cz), (0.006, ty * cy, tz * cz), cor)
        _transformar(mw, Matrix.Translation((s * xw, -0.05 * cy, 0)) @ Matrix.Rotation(math.radians(s * 11), 4, 'Z')
                     @ Matrix.Rotation(math.radians(-s * 12), 4, 'Y') @ Matrix.Translation((0, 0.05 * cy, 0)))
    # cauda
    if cauda['forma']:
        mt = _marco()
        e = 0.018
        _cauda(cauda['forma'], cauda['comp'], cauda['larg'] * cx, e, cores['cauda'])
        for (x, y, tx, ty, cor) in marcas_cauda:
            for sx in ((1, -1) if x else (1,)):
                L.mancha((sx * x, y, e / 2), (tx, ty, 0.005), cor)
        _transformar(mt, Matrix.Translation((0, 0.19 * cy, 0.035 * cz)) @ _rx(-cauda['queda']))
    if corpo_extra:
        corpo_extra(ctx)
    R = _rx(-inclinacao)
    _transformar(m0, R)
    ctx['R'] = R

    # --- cabeça nivelada no pescoço ------------------------------------------------------------------------
    cr = cabeca
    pescoco = R @ Vector((0, -0.24 * cy, 0.05 * cz))
    H = pescoco + Vector((0, -0.5 * cr, 0.42 * cr))
    ctx['H'] = tuple(H)
    ex, ey, ez = esc_cabeca
    L.esfera(cr, tuple(H), cores['cabeca'], escala=esc_cabeca, nome='cabeca')
    base = H + Vector((0, -0.8 * cr * ey, -0.1 * cr * ez))
    ctx['bico_base'] = tuple(base)
    ctx['bico'] = _bico(tuple(base), bico['comp'], bico['r'], bico['curva'], bico['angulo'], cores['bico'],
                        bico['achatado'], bico['gancho'])
    po = (0.74 * cr * ex, H.y - 0.42 * cr * ey, H.z + 0.2 * cr * ez)
    ctx['olho'] = po
    L.olhos(po, olho * cr, cor=cor_olho)
    if cabeca_extra:
        cabeca_extra(ctx)

    # --- pernas e apoio --------------------------------------------------------------------------------------
    quadris = [R @ Vector((s * 0.055 * cx, 0.03 * cy, -0.1 * cz)) for s in (1, -1)]
    zq = min(q.z for q in quadris)
    rp = 0.012
    if pose in ('galho', 'chao'):
        zp = zq - perna
        for q in quadris:
            pe = Vector((q.x * 1.1, q.y - 0.01, zp))
            L.cano(tuple(q), tuple(pe), rp, cores['pata'], lados=3)
            L.cano(tuple(pe), tuple(pe + Vector((0, -0.06, -0.008))), rp * 0.8, cores['pata'], lados=3)
            L.cano(tuple(pe), tuple(pe + Vector((0, 0.045, -0.008))), rp * 0.8, cores['pata'], lados=3)
        ctx['pes_z'] = zp
        if pose == 'galho':
            rg = 0.022
            g = galho or {}
            meio = (quadris[0].y + quadris[1].y) / 2
            L.cano((-g.get('meio', 0.22), meio, zp - rg), (g.get('meio', 0.22), meio, zp - rg), rg, galho_cor, lados=6)
            ctx['galho'] = (meio, zp - rg, rg)
    elif pose == 'vertical':      # talo de capim/taboa inclinado sob os pés, subindo para o lado -X
        rg = 0.016
        g = galho or {}
        ang = math.radians(g.get('angulo', 40))
        d = Vector((-math.sin(ang), 0, math.cos(ang)))
        meio = (quadris[0].y + quadris[1].y) / 2 - 0.01
        F = Vector((0, meio, zq - perna))
        for q in quadris:
            t = (q.x * 0.8) / d.x
            pe = F + d * t
            L.cano(tuple(q), tuple(pe + Vector((0, 0, rg))), rp, cores['pata'], lados=3)
            L.cano(tuple(pe + Vector((0, 0, rg))), tuple(pe + Vector((0, -0.045, 0))), rp * 0.8, cores['pata'], lados=3)
        L.cano(tuple(F - d * g.get('abaixo', 0.32)), tuple(F + d * g.get('acima', 0.5)), rg, galho_cor, lados=6)
        ctx['galho'] = (meio, F.z, rg)
    else:                          # 'tronco': tronco vertical diante do peito
        g = galho or {}
        rt = g.get('r', 0.07)
        yt = min(q.y for q in quadris) - perna * 0.7 - rt
        for q in quadris:
            pe = Vector((q.x * 1.6, yt + rt * 0.92, q.z - perna * 0.25))
            L.cano(tuple(q), tuple(pe), rp, cores['pata'], lados=3)
        L.cano((0, yt, g.get('baixo', -0.42)), (0, yt, g.get('cima', 0.42)), rt, galho_cor, lados=7)
        ctx['tronco'] = (yt, rt)
    return ctx
