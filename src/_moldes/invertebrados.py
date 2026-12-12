"""
Moldes dos invertebrados: borboletas e mariposas de asas abertas (com desenho das asas recortado no contorno),
libélulas e donzelinhas, besouros, formigas, caranguejos, eglas, estrelas-do-mar, ouriço, anêmona, corais,
caramujos, lesma e vieira. Uso: `from _moldes import invertebrados as M` (depois de `import lib as L`).

Convenção dos insetos: cabeça para -Y, corpo ao longo de Y, apoiados em z = 0 pelas pernas.
Asas de borboleta: contorno 2D da asa DIREITA em coordenadas locais (x para fora, y para trás), raiz perto de
x = 0; o lado esquerdo é espelhado. Desenhos (faixas, pontos, ocelos, veias) usam as mesmas coordenadas e são
recortados no contorno da asa, em camadas finas logo acima dela.
"""
import math
import random

import bmesh
from mathutils import Vector

import lib as L

L.PALETA.update({
    'invertebrados_vidro': '#c2d3d9',          # asa transparente (vista sobre fundo claro)
    'invertebrados_vidro_ambar': '#e3cf8e',
    'invertebrados_azul_morfo': '#2a8ff2',
    'invertebrados_azul_iris': '#2fb6c8',      # faixa iridescente da Prepona
    'invertebrados_azul_metal': '#3256c8',
    'invertebrados_lilas_cinza': '#a99cc0',
    'invertebrados_marrom_asa': '#6b4a30',
    'invertebrados_ocre': '#d39a3a',
    'invertebrados_laranja_asa': '#ee7d1c',
    'invertebrados_vermelho_asa': '#d8262c',
    'invertebrados_rosa_parides': '#e45d86',
    'invertebrados_creme_asa': '#f1e6c4',
    'invertebrados_verde_odonata': '#7fc23a',
    'invertebrados_turquesa_olho': '#2ec4c0',
    'invertebrados_azul_guaiamum': '#6f7fb6',
    'invertebrados_lilas_guaiamum': '#a7a0c8',
    'invertebrados_garra_clara': '#e6e1d6',
    'invertebrados_amarelo_carang': '#f2ae1c',
    'invertebrados_laranja_estrela': '#df5a26',
    'invertebrados_tuberculo': '#f2b04a',
    'invertebrados_roxo_estrela': '#5b3c9c',
    'invertebrados_cinza_estrela': '#8f8a8c',
    'invertebrados_tentaculo': '#eadfc2',
    'invertebrados_ponta_rosa': '#d870ad',
    'invertebrados_coluna': '#d99a5a',
    'invertebrados_coral_creme': '#d8ccaa',
    'invertebrados_coral_cinza': '#9a9586',
    'invertebrados_coral_verde': '#7f8c6c',
    'invertebrados_coral_marrom': '#8b7658',
    'invertebrados_teste_verde': '#7a925a',
    'invertebrados_concha': '#7a4a32',
    'invertebrados_concha_clara': '#b8946a',
    'invertebrados_concha_oliva': '#9c9472',
    'invertebrados_pe_caramujo': '#5e5048',
    'invertebrados_lesma': '#8a5f3e',
    'invertebrados_vieira': '#b8432e',
    'invertebrados_vieira_clara': '#f0dcc0',
    'invertebrados_egla': '#7a5636',
    'invertebrados_egla_escura': '#4f3624',
    'invertebrados_preto_brilho': '#15161a',
    'invertebrados_vermelho_pronoto': '#a3262e',
    'invertebrados_vermelho_odonata': '#d42a2a',
    'invertebrados_rosa_odonata': '#e0607e',
    'invertebrados_azul_odonata': '#3aa6e6',
    'invertebrados_preto_azulado': '#1f2a44',
    'invertebrados_azul_aranha': '#3f63b4',    # caranguejeira-azul
    'invertebrados_pelo_aranha': '#4a3a4e',    # abdome peludo da caranguejeira-azul
})


# --- malha ------------------------------------------------------------------------------------------------

def _sem_repetidos(pts, tol=1e-6):
    out = []
    for p in pts:
        if not out or (Vector(p) - Vector(out[-1])).length > tol:
            out.append(p)
    if len(out) > 1 and (Vector(out[0]) - Vector(out[-1])).length <= tol:
        out.pop()
    return out


def face(pts, cor, cima=(0, 0, 1), nome='face'):
    """Uma face plana (n-ágono) virada para `cima`. Custo: n − 2 triângulos."""
    pts = _sem_repetidos(pts)
    if len(pts) < 3:
        return None
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(p) for p in pts])
    f.normal_update()
    if f.normal.dot(Vector(cima)) < 0:
        bmesh.ops.reverse_faces(bm, faces=[f])
    return L._objeto(bm, cor, nome)


def placa(baixo, cima, cor, nome='placa'):
    """Prisma entre dois polígonos 3D com o mesmo número de pontos (baixo e cima)."""
    bm = bmesh.new()
    a = [bm.verts.new(p) for p in baixo]
    b = [bm.verts.new(p) for p in cima]
    n = len(a)
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return L._objeto(bm, cor, nome)


def malha(verts, faces_cor, nome='malha'):
    """Malha com vértices compartilhados e uma cor por face: faces_cor = [((i, j, k, ...), cor), ...]."""
    por_cor = {}
    for idx, cor in faces_cor:
        por_cor.setdefault(cor, []).append(idx)
    for cor, faces in por_cor.items():
        bm = bmesh.new()
        mapa = {}
        for idx in faces:
            vs = []
            for i in idx:
                if i not in mapa:
                    mapa[i] = bm.verts.new(verts[i])
                vs.append(mapa[i])
            try:
                bm.faces.new(vs)
            except ValueError:
                pass
        L._objeto(bm, cor, nome)


def perna(pontos, r, cor, lados=4):
    """Perna/antena articulada: canos ligando os pontos em sequência (4·lados − 4 tris cada trecho)."""
    for a, b in zip(pontos[:-1], pontos[1:]):
        L.cano(a, b, r, cor, lados=lados)


def par_perna(pontos, r, cor, lados=4):
    perna(pontos, r, cor, lados)
    perna([(-p[0], p[1], p[2]) for p in pontos], r, cor, lados)


# --- geometria 2D -----------------------------------------------------------------------------------------

def _area(poly):
    return sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly))) / 2


def _casco(pts):
    """Casco convexo (anti-horário)."""
    p = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))
    if len(p) < 3:
        return p

    def cruz(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    baixo, cima = [], []
    for q in p:
        while len(baixo) >= 2 and cruz(baixo[-2], baixo[-1], q) <= 0:
            baixo.pop()
        baixo.append(q)
    for q in reversed(p):
        while len(cima) >= 2 and cruz(cima[-2], cima[-1], q) <= 0:
            cima.pop()
        cima.append(q)
    return baixo[:-1] + cima[:-1]


def recortar(sujeito, recorte):
    """Sutherland–Hodgman: `sujeito` recortado pelo polígono convexo `recorte`."""
    rc = list(recorte)
    if _area(rc) < 0:
        rc.reverse()
    saida = list(sujeito)
    for i in range(len(rc)):
        a, b = rc[i], rc[(i + 1) % len(rc)]
        entrada, saida = saida, []
        if not entrada:
            break

        def dentro(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0

        def inter(p, q):
            x1, y1, x2, y2 = p[0], p[1], q[0], q[1]
            x3, y3, x4, y4 = a[0], a[1], b[0], b[1]
            den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
            if abs(den) < 1e-12:
                return q
            t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
            return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
        for j in range(len(entrada)):
            p, q = entrada[j - 1], entrada[j]
            if dentro(q):
                if not dentro(p):
                    saida.append(inter(p, q))
                saida.append(q)
            elif dentro(p):
                saida.append(inter(p, q))
    return saida


def circulo(c, r, lados=6, esc=(1, 1)):
    return [(c[0] + r * esc[0] * math.cos(2 * math.pi * k / lados),
             c[1] + r * esc[1] * math.sin(2 * math.pi * k / lados))
            for k in range(lados)]


def retangulo(p1, p2, larg, larg2=None):
    """Faixa de p1 a p2 (largura larg em p1 e larg2 em p2)."""
    larg2 = larg if larg2 is None else larg2
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    return [(p1[0] + nx * larg / 2, p1[1] + ny * larg / 2), (p2[0] + nx * larg2 / 2, p2[1] + ny * larg2 / 2),
            (p2[0] - nx * larg2 / 2, p2[1] - ny * larg2 / 2), (p1[0] - nx * larg / 2, p1[1] - ny * larg / 2)]


# --- desenhos de asa (todos em coordenadas locais da asa direita) ---------------------------------------

def poli(pts, cor):
    return ('poli', pts, cor)


def miolo(f, cor, centro=(0.08, 0.0)):
    """Contorno da asa encolhido por f em direção a `centro`: deixa a borda externa com a cor de baixo."""
    return ('miolo', f, cor, centro)


def faixa(p1, p2, larg, cor, larg2=None):
    return ('poli', retangulo(p1, p2, larg, larg2), cor)


def ponto(c, r, cor, lados=6, esc=(1, 1)):
    return ('poli', circulo(c, r, lados, esc), cor)


def ocelo(c, r, cores=('preto', 'amarelo_ouro', 'branco'), lados=8):
    """Olho falso: círculos concêntricos, de fora para dentro."""
    return ('ocelo', c, r, cores, lados)


def veias(cor, larg=0.025, raiz=(0.06, -0.02), extra=()):
    """Nervuras: faixas finas da raiz até cada vértice externo do contorno (e até os pontos `extra`)."""
    return ('veias', cor, larg, raiz, extra)


def _desenho(el, contorno):
    """Converte um elemento de desenho em [(polígono 2D, cor), ...] (cada item vira uma camada)."""
    tipo = el[0]
    if tipo == 'poli':
        return [[(el[1], el[2])]]
    if tipo == 'miolo':
        f, cor, (cx, cy) = el[1], el[2], el[3]
        return [[([(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in contorno], cor)]]
    if tipo == 'ocelo':
        c, r, cores, lados = el[1], el[2], el[3], el[4]
        n = len(cores)
        return [[(circulo(c, r * (1 - i / (n + 0.4)), lados), cor)] for i, cor in enumerate(cores)]
    if tipo == 'veias':
        cor, larg, raiz, extra = el[1], el[2], el[3], el[4]
        alvos = [p for p in contorno if math.hypot(p[0] - raiz[0], p[1] - raiz[1]) > 0.35] + list(extra)
        return [[(retangulo(raiz, p, larg * 1.4, larg * 0.6), cor) for p in alvos]]
    raise ValueError(tipo)


# --- borboletas e mariposas ---------------------------------------------------------------------------------

# Contornos (asa anterior, asa posterior) da asa direita; corpo de ~1,1 de comprimento.
ASAS = {
    'ninfalida': ([(0.02, -0.12), (0.3, -0.45), (0.85, -0.78), (1.12, -0.72), (1.05, -0.42), (0.75, -0.04),
                   (0.1, 0.06)],
                  [(0.03, -0.02), (0.55, -0.12), (0.86, 0.1), (0.84, 0.45), (0.58, 0.74), (0.26, 0.78), (0.05, 0.36)]),
    'papilio': ([(0.02, -0.12), (0.35, -0.5), (1.0, -0.86), (1.22, -0.8), (1.02, -0.38), (0.62, -0.02), (0.08, 0.05)],
                [(0.03, -0.02), (0.5, -0.1), (0.8, 0.14), (0.74, 0.55), (0.46, 0.84), (0.2, 0.84), (0.05, 0.4)]),
    'longa': ([(0.02, -0.1), (0.4, -0.38), (1.0, -0.62), (1.24, -0.56), (1.1, -0.34), (0.52, -0.02), (0.08, 0.04)],
              [(0.03, -0.02), (0.52, -0.06), (0.74, 0.14), (0.66, 0.44), (0.38, 0.56), (0.08, 0.36)]),
    'morfo': ([(0.02, -0.12), (0.35, -0.52), (0.95, -0.84), (1.22, -0.78), (1.16, -0.4), (0.8, 0.0), (0.1, 0.08)],
              [(0.03, -0.02), (0.6, -0.08), (0.96, 0.15), (0.96, 0.52), (0.66, 0.86), (0.3, 0.86), (0.06, 0.4)]),
    'caraxine': ([(0.02, -0.12), (0.35, -0.52), (0.96, -0.84), (1.12, -0.78), (0.98, -0.5), (0.86, -0.2), (0.6, 0.02),
                  (0.08, 0.06)],
                 [(0.03, -0.02), (0.56, -0.12), (0.86, 0.12), (0.8, 0.5), (0.62, 0.8), (0.3, 0.86), (0.06, 0.4)]),
    'pequena': ([(0.02, -0.1), (0.3, -0.42), (0.78, -0.66), (0.95, -0.58), (0.9, -0.2), (0.6, 0.05), (0.08, 0.06)],
                [(0.03, -0.02), (0.5, -0.06), (0.76, 0.14), (0.74, 0.44), (0.46, 0.64), (0.2, 0.6), (0.05, 0.3)]),
    'saltadora': ([(0.02, -0.1), (0.3, -0.42), (0.86, -0.7), (1.0, -0.62), (0.8, -0.16), (0.46, 0.05), (0.08, 0.05)],
                  [(0.03, -0.02), (0.46, -0.06), (0.64, 0.14), (0.58, 0.4), (0.32, 0.5), (0.06, 0.3)]),
    'satirina': ([(0.02, -0.12), (0.3, -0.46), (0.76, -0.72), (0.98, -0.64), (0.98, -0.3), (0.72, 0.02), (0.08, 0.06)],
                 [(0.03, -0.02), (0.56, -0.1), (0.86, 0.14), (0.84, 0.48), (0.56, 0.74), (0.26, 0.72), (0.05, 0.35)]),
    'saturnideo': ([(0.02, -0.15), (0.4, -0.5), (1.0, -0.74), (1.1, -0.62), (0.86, -0.05), (0.5, 0.12), (0.1, 0.1)],
                   [(0.03, -0.0), (0.5, 0.0), (0.8, 0.2), (0.72, 0.5), (0.42, 0.62), (0.1, 0.45)]),
    'esfinge': ([(0.02, -0.12), (0.45, -0.3), (1.1, -0.42), (1.16, -0.28), (0.86, -0.02), (0.4, 0.1), (0.08, 0.08)],
                [(0.03, 0.0), (0.4, 0.02), (0.56, 0.16), (0.46, 0.32), (0.2, 0.36), (0.05, 0.25)]),
}

Z_CORPO = 0.14


def _xf_asa(lado, ang, raiz):
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)

    def f(x, y, z=0.0):
        X = x * ca - z * sa
        Z = x * sa + z * ca
        return (lado * (raiz[0] + X), raiz[1] + y, raiz[2] + Z)
    return f


def asa(contorno, cor, desenho=(), ang=14, dz=0.0, esp=0.012, raiz=(0.05, 0.0, Z_CORPO + 0.02), caudas=()):
    """Asa direita e esquerda: placa fina + camadas de desenho recortadas no contorno.
    caudas = [(p1, p2, larg, cor)]."""
    casco = _casco(contorno)
    for lado in (1, -1):
        xf = _xf_asa(lado, ang, raiz)
        placa([xf(x, y, dz - esp / 2) for x, y in contorno], [xf(x, y, dz + esp / 2) for x, y in contorno], cor, 'asa')
        for p1, p2, larg, cor_c in caudas:
            q = retangulo(p1, p2, larg, larg * 0.5)
            placa([xf(x, y, dz - esp / 2) for x, y in q], [xf(x, y, dz + esp / 2) for x, y in q], cor_c, 'cauda')
        z = dz + esp / 2 + 0.003
        for el in desenho:
            for camada in _desenho(el, contorno):
                for pol, cor_d in camada:
                    rec = recortar(pol, casco)
                    if len(rec) >= 3:
                        cima = Vector(xf(0, 0, 1)) - Vector(xf(0, 0, 0))
                        face([xf(x, y, z) for x, y in rec], cor_d, cima=tuple(cima))
                z += 0.0035


def borboleta(asas, cor_ant, cor_post=None, des_ant=(), des_post=(), cor_corpo='preto', cor_cabeca=None,
              ang=14, pernas=4, antena='clava', cor_antena=None, caudas=(), corpo=1.0, abdomen=0.62, cor_abdomen=None,
              cor_olho='olho'):
    """
    Borboleta/mariposa pousada de asas abertas, vista de cima, asas levemente erguidas (ang em graus).
    asas: chave de ASAS ou (anterior, posterior). pernas: 4 (ninfalídeos) ou 6. antena: 'clava', 'gancho'
    (hesperiídeos) ou 'pente' (mariposas). caudas: [(p1, p2, larg, cor)] na asa posterior. corpo: grossura.
    """
    fa, ha = ASAS[asas] if isinstance(asas, str) else asas
    cor_post = cor_post or cor_ant
    z = Z_CORPO
    asa(ha, cor_post, des_post, ang=ang, dz=0.0, caudas=caudas)
    asa(fa, cor_ant, des_ant, ang=ang, dz=0.045)
    g = corpo
    # tórax e abdome
    L.tubo([(0, -0.4, z + 0.01), (0, -0.3, z + 0.03), (0, -0.05, z + 0.03), (0, 0.05, z + 0.01)],
           [(0.05 * g, 0.05 * g), (0.075 * g, 0.075 * g), (0.07 * g, 0.07 * g), (0.05 * g, 0.05 * g)],
           cor_corpo, lados=6)
    L.tubo([(0, 0.02, z + 0.01), (0, 0.2, z + 0.02), (0, abdomen * 0.75, z + 0.01), (0, abdomen, z - 0.01)],
           [(0.045 * g, 0.045 * g), (0.055 * g, 0.05 * g), (0.04 * g, 0.035 * g), 0], cor_abdomen or cor_corpo, lados=5)
    # cabeça, olhos, antenas
    L.tubo([(0, -0.5, z + 0.01), (0, -0.46, z + 0.02), (0, -0.39, z + 0.02)],
           [(0.03 * g, 0.03 * g), (0.055 * g, 0.05 * g), (0.05 * g, 0.045 * g)], cor_cabeca or cor_corpo, lados=5)
    L.olhos((0.045 * g, -0.47, z + 0.03), 0.022 * g, cor=cor_olho)
    ca = cor_antena or cor_corpo
    for s in (1, -1):
        base = (s * 0.02, -0.5, z + 0.04)
        if antena == 'pente':
            ponta = (s * 0.2, -0.78, z + 0.12)
            L.cano(base, ponta, 0.01, ca, lados=3)
            # antena plumosa: pena triangular rente à haste, aberta para fora
            fora = [base, (s * 0.16, -0.52, z + 0.07), (s * 0.27, -0.7, z + 0.11), ponta, (s * 0.1, -0.66, z + 0.09)]
            placa([(p[0], p[1], p[2] - 0.004) for p in fora], [(p[0], p[1], p[2] + 0.004) for p in fora], ca, 'pena')
        elif antena == 'gancho':
            meio = (s * 0.14, -0.78, z + 0.12)
            ponta = (s * 0.24, -0.84, z + 0.12)
            L.cano(base, meio, 0.009, ca, lados=3)
            L.cano(meio, ponta, 0.016, ca, lados=3)
        else:
            ponta = (s * 0.2, -0.95, z + 0.14)
            L.cano(base, ponta, 0.008, ca, lados=3)
            L.mancha(ponta, (0.02, 0.035, 0.02), ca)
    # pernas finas até o chão
    ys = (-0.32, -0.2, -0.08) if pernas == 6 else (-0.24, -0.1)
    for i, y in enumerate(ys):
        dy = (-0.1, 0.0, 0.12)[i] if pernas == 6 else (-0.02, 0.12)[i]
        par_perna([(0.03, y, z - 0.02), (0.13, y + dy * 0.5, z + 0.03), (0.2, y + dy, 0.0)], 0.009, cor_corpo, lados=3)


# --- libélulas e donzelinhas -------------------------------------------------------------------------------

def libelula(cor_torax, cor_abdomen, cor_olho, comp=1.0, asas='abertas', cor_asa='invertebrados_vidro',
             cor_estigma='marrom_escuro', aneis=(), manchas=(), cor_ponta=None, grosso=1.0, envergadura=None,
             olhos_juntos=True, cor_pernas='preto', mancha_asa=None):
    """
    Libélula (asas 'abertas', horizontais) ou donzelinha (asas 'fechadas' sobre o abdome), pousada nas pernas.
    comp = comprimento do abdome (corpo total ≈ comp + 0,5). aneis = [(t, cor)] anéis no abdome (t de 0 a 1);
    manchas = [(t, cor, tam)] pares de pintas no dorso do abdome; cor_ponta = segmentos finais.
    """
    z = 0.12
    g = grosso
    # cabeça e olhos
    if olhos_juntos:
        L.esfera(0.075 * g, (0.05 * g, -0.5, z + 0.04), cor_olho, escala=(1, 1, 0.9))
        L.esfera(0.075 * g, (-0.05 * g, -0.5, z + 0.04), cor_olho, escala=(1, 1, 0.9))
        L.cano((0, -0.47, z), (0, -0.58, z - 0.01), 0.035 * g, cor_torax, lados=5)
    else:
        L.cano((0.075, -0.47, z + 0.02), (-0.075, -0.47, z + 0.02), 0.03, cor_torax, lados=5)
        L.par(L.mancha, (0.085, -0.47, z + 0.03), (0.035, 0.035, 0.035), cor_olho)
    # tórax
    L.tubo([(0, -0.45, z + 0.01), (0, -0.35, z + 0.04), (0, -0.2, z + 0.04), (0, -0.12, z + 0.01)],
           [(0.04 * g, 0.04 * g), (0.07 * g, 0.08 * g), (0.065 * g, 0.075 * g), (0.03 * g, 0.03 * g)], cor_torax,
           lados=6)
    # abdome fino e longo
    y0 = -0.12
    pts = [(0, y0, z + 0.01), (0, y0 + 0.08, z + 0.02), (0, y0 + comp * 0.5, z + 0.02), (0, y0 + comp, z + 0.0)]
    L.tubo(pts, [0.028 * g, 0.022 * g, 0.02 * g, 0.018 * g], cor_abdomen, lados=4)
    if cor_ponta:
        L.cano((0, y0 + comp * 0.84, z + 0.007), (0, y0 + comp + 0.005, z), 0.022 * g, cor_ponta, lados=4)
    for t, cor in aneis:
        y = y0 + comp * t
        L.cano((0, y - 0.012, z + 0.02 - 0.02 * t), (0, y + 0.012, z + 0.02 - 0.02 * t), 0.025 * g, cor, lados=4)
    for t, cor, tam in manchas:
        y = y0 + comp * t
        L.par(L.mancha, (0.012 * g, y, z + 0.035 * g - 0.02 * t), (tam * 0.6, tam, tam * 0.4), cor)
    # pernas
    for y, dy in ((-0.4, -0.1), (-0.32, 0.0), (-0.24, 0.1)):
        par_perna([(0.03, y, z - 0.03), (0.12, y + dy * 0.5, z + 0.02), (0.18, y + dy, 0.0)], 0.009, cor_pernas,
                  lados=3)
    # asas
    esp = 0.01
    if asas == 'abertas':
        env = envergadura or (comp + 0.5) * 1.2
        meia = env / 2
        ant = [(0.0, -0.04), (meia * 0.3, -0.09), (meia * 0.85, -0.11), (meia, -0.07), (meia * 0.96, 0.02),
               (meia * 0.4, 0.06), (0.0, 0.04)]
        post = [(0.0, -0.04), (meia * 0.3, -0.08), (meia * 0.85, -0.09), (meia * 0.98, -0.04), (meia * 0.9, 0.06),
                (meia * 0.35, 0.15), (0.0, 0.12)]
        for (yb, cont, angz) in ((-0.33, ant, -6), (-0.2, post, 4)):
            for s in (1, -1):
                ca, sa = math.cos(math.radians(angz)), math.sin(math.radians(angz))

                def xf(x, y, zz, s=s, yb=yb, ca=ca, sa=sa):
                    X, Y = x * ca - y * sa, x * sa + y * ca
                    return (s * (0.05 + X), yb + Y, z + 0.07 + zz + X * 0.06)
                placa([xf(x, y, -esp / 2) for x, y in cont], [xf(x, y, esp / 2) for x, y in cont], cor_asa, 'asa')
                face([xf(x, y, esp / 2 + 0.003) for x, y in circulo((meia * 0.87, -0.075), 0.035, 4, (1.3, 0.6))],
                     cor_estigma)
                if mancha_asa:
                    face([xf(x, y, esp / 2 + 0.002) for x, y in recortar(circulo((meia * 0.85, 0.0), meia * 0.22, 6,
                                                                                  (1, 0.6)), _casco(cont))], mancha_asa)
    else:
        # donzelinha: asas juntas, erguidas acima do abdome, apontando para trás
        lam = [(-0.26, 0.0), (-0.1, 0.035), (0.3, 0.075), (comp * 0.5, 0.095), (comp * 0.56, 0.08), (comp * 0.5, 0.05),
               (0.25, 0.03), (-0.1, 0.0)]
        for x in (0.006, -0.006):
            L.lamina(lam, esp, cor_asa, pos=(x, 0, z + 0.035))
        L.par(L.mancha, (0.012, comp * 0.5, z + 0.035 + 0.088), (0.003, 0.03, 0.01), cor_estigma)


# --- estrelas-do-mar, ouriço, anêmona, corais ------------------------------------------------------------

def estrela(n, R, cor, larg=0.2, alt=0.07, disco=0.22, cor_borda=None, borda=0.05, comps=None, lados=6,
            giro=0.0, ponta=0.0, cor_disco=None):
    """
    Estrela-do-mar deitada: n braços de comprimento R (ou `comps` por braço), largura `larg` na base e altura `alt`.
    cor_borda: placas marginais (braço mais largo e mais baixo por baixo, como em Astropecten).
    Devolve uma função pos(i, t, lado=0) → (x, y, z) no dorso do braço i na fração t (lado em −1..1).
    """
    comps = comps or [R] * n
    eixos = []
    for i in range(n):
        a = math.radians(-90 + giro + 360 * i / n)
        d = (math.cos(a), math.sin(a))
        Ri = comps[i]
        eixos.append((d, Ri))

        def pts(f_alt):
            return [(d[0] * disco * 0.4, d[1] * disco * 0.4, alt * f_alt),
                    (d[0] * Ri * 0.45, d[1] * Ri * 0.45, alt * f_alt * 0.8 + ponta * 0.2),
                    (d[0] * Ri, d[1] * Ri, alt * 0.25 + ponta)]
        L.tubo(pts(1.0), [(larg, alt), (larg * 0.62, alt * 0.75), 0], cor, lados=lados)
        if cor_borda:
            L.tubo(pts(0.7), [(larg + borda, alt * 0.7), ((larg + borda) * 0.62, alt * 0.55), 0], cor_borda, lados=4)
    L.cupula(disco, (0, 0, 0), cor_disco or cor, lados=max(n, 5) * (2 if n < 7 else 1), aneis=2,
             escala=(1, 1, alt * 1.9 / disco))

    def pos(i, t, lado=0.0):
        d, Ri = eixos[i]
        r = disco * 0.4 + (Ri - disco * 0.4) * t
        largura = larg * (1 - t * 0.75)
        perp = (-d[1], d[0])
        h = alt * (1.85 - 0.9 * t) if t < 0.45 else alt * (1.2 - 0.9 * t) + ponta * t
        h = max(h * (1 - 0.5 * abs(lado) ** 2), alt * 0.2)
        return (d[0] * r + perp[0] * largura * lado, d[1] * r + perp[1] * largura * lado, h)
    return pos


def espinhos_esfera(centro, raio, n, comp, cor, r=0.012, z_min=0.1, semente=1, escala=(1, 1, 1)):
    """Espinhos (cones de 3 lados, 4 tris) distribuídos na metade de cima de um elipsoide."""
    rnd = random.Random(semente)
    cx, cy, cz = centro
    ga = math.pi * (3 - math.sqrt(5))
    for k in range(n):
        zz = 1 - (k + 0.5) / n
        if zz < z_min:
            continue
        rr = math.sqrt(1 - zz * zz)
        th = ga * k + rnd.uniform(-0.2, 0.2)
        nx, ny, nz = rr * math.cos(th), rr * math.sin(th), zz
        p = (cx + nx * raio * escala[0], cy + ny * raio * escala[1], cz + nz * raio * escala[2])
        q = (p[0] + nx * comp, p[1] + ny * comp, p[2] + nz * comp)
        L.cano(p, q, r, cor, lados=3, r2=0)


# --- conchas -----------------------------------------------------------------------------------------------

def espiral(voltas, a, b, k, h, cor, n=14, lados=6, eixo_rot=(0, 0, 0), pos=(0, 0, 0), cor_boca=None, fase=0.0,
            sentido=-1):
    """
    Concha espiral (caramujo): tubo em hélice logarítmica. Raio do eixo a·e^(kθ), raio do tubo b·e^(kθ),
    altura −h·e^(kθ) (espira para cima). `fase` (graus) gira em torno do próprio eixo antes de eixo_rot; depois
    move para pos. A boca termina no ângulo fase (lado +X local quando fase = 0) e leva cor_boca. sentido −1 =
    dextrógira (cresce no sentido horário vista do ápice), +1 = sinistrógira.
    """
    from mathutils import Matrix
    M_ = Matrix.Translation(pos) @ L._rotacao(eixo_rot)
    th_max = 2 * math.pi * voltas
    pts, rs = [], []
    for i in range(n):
        th = th_max * (1 - (1 - i / (n - 1)) ** 1.8)   # mais pontos na última volta (a mais visível)
        e = math.exp(k * (th - th_max))
        R = a * e
        ang = sentido * (th - th_max) + math.radians(fase)
        pts.append(tuple(M_ @ Vector((R * math.cos(ang), R * math.sin(ang), -h * e))))
        rs.append(b * e if i > 0 else 0)
    L.tubo(pts, rs, cor, lados=lados)
    if cor_boca:
        # boca: disco escuro logo depois do fim do tubo
        p1, p0 = Vector(pts[-1]), Vector(pts[-2])
        d = (p1 - p0).normalized()
        L.cano(tuple(p1 - d * 0.005), tuple(p1 + d * 0.01), rs[-1] * 0.82, cor_boca, lados=lados)
    return pts, rs


def leque(raio, abertura, raios_n, aneis_n, altura, ondas, cor_fn, rot=(0, 0, 0), pos=(0, 0, 0), sinal=1,
          esp=0.015, cor_dentro='invertebrados_vieira_clara'):
    """
    Valva de vieira: leque de `raios_n` costelas e `aneis_n` anéis, abaulado (altura, para +Z com sinal=1) e
    ondulado (ondas). Vértice (charneira) na origem, abre para −Y. cor_fn(i_costela, j_anel) → cor da face de fora;
    a face de dentro (deslocada `esp` para o lado côncavo) leva cor_dentro.
    """
    from mathutils import Matrix
    M_ = Matrix.Translation(pos) @ L._rotacao(rot)

    def grade(dz):
        vs = [tuple(M_ @ Vector((0, 0, dz)))]
        idx = {}
        for j in range(1, aneis_n + 1):
            f = j / aneis_n
            for i in range(raios_n + 1):
                a = math.radians(-90 - abertura / 2 + abertura * i / raios_n)
                r = raio * f
                z = sinal * (altura * math.sin(math.pi * f * 0.9) * (1 - 0.25 * abs(i / raios_n - 0.5) * 2)
                             + ondas * f * (1 if i % 2 else -1))
                idx[(i, j)] = len(vs)
                vs.append(tuple(M_ @ Vector((r * math.cos(a), r * math.sin(a), z + dz))))
        return vs, idx
    for lado, dz in ((1, 0.0), (-1, -sinal * esp)):
        verts, idx = grade(dz)
        faces = []
        for i in range(raios_n):
            quads = [(0, idx[(i, 1)], idx[(i + 1, 1)])]
            quads += [(idx[(i, j)], idx[(i, j + 1)], idx[(i + 1, j + 1)], idx[(i + 1, j)]) for j in range(1, aneis_n)]
            for j, q in enumerate(quads):
                q = q if (lado * sinal) > 0 else tuple(reversed(q))
                faces.append((q, cor_fn(i, j) if lado == 1 else cor_dentro))
        malha(verts, faces, 'valva')


# --- crustáceos --------------------------------------------------------------------------------------------

def garra(base, cotovelo, pulso, ponta, r, cor, cor_dedo=None, palma=1.0, abre=0.35, lados=5):
    """Quelípodo: braço (base→cotovelo→pulso), palma grossa (pulso→ponta) e dois dedos que se abrem."""
    L.cano(base, cotovelo, r * 0.7, cor, lados=4)
    L.cano(cotovelo, pulso, r * 0.75, cor, lados=4)
    pw, pp = Vector(pulso), Vector(ponta)
    d = pp - pw
    meio = pw + d * 0.6
    L.tubo([tuple(pw), tuple(pw + d * 0.25), tuple(meio)],
           [r * 0.8 * palma, r * 1.2 * palma, r * 1.0 * palma], cor, lados=lados)
    lado = d.cross(Vector((0, 0, 1))).normalized()
    cima = Vector((0, 0, 1))
    cd = cor_dedo or cor
    fixo = meio + d * 0.4 - cima * d.length * abre * 0.25
    movel = meio + d * 0.4 + cima * d.length * abre * 0.45 + lado * 0.0
    L.cano(tuple(meio - cima * r * 0.3), tuple(fixo), r * 0.55, cd, lados=4, r2=0)
    L.cano(tuple(meio + cima * r * 0.4), tuple(movel), r * 0.5, cd, lados=4, r2=0)


def pernas_caranguejo(ys, x0, z0, alcance, altura, r, cor, lados=4, abrir=1.0):
    """Pares de pernas andadeiras saindo de (±x0, y, z0) até o chão, joelho erguido."""
    for i, y in enumerate(ys):
        dy = (y - sum(ys) / len(ys)) * 1.5 * abrir
        par_perna([(x0, y, z0), (x0 + alcance * 0.55, y + dy * 0.6, z0 + altura),
                   (x0 + alcance, y + dy * 1.3, 0.0)], r, cor, lados)


# --- formigas e besouros -----------------------------------------------------------------------------------

def antena_cotovelo(base, cotovelo, ponta, r, cor, clava=None):
    """Antena dobrada (escapo + funículo), dos dois lados; base/cotovelo/ponta do lado +X."""
    for s in (1, -1):
        b, c, p = [(s * q[0], q[1], q[2]) for q in (base, cotovelo, ponta)]
        L.cano(b, c, r, cor, lados=3)
        L.cano(c, p, r * 0.85, cor, lados=3)
        if clava:
            L.mancha(p, clava, cor)


def formiga(cor, tipo='atta', cor_pernas=None, brilho=None):
    """
    Formiga em pé, cabeça para −Y. tipo 'atta' (saúva: cabeça larga em coração com espinhos na nuca, espinhos
    no tórax, dois nós no pecíolo) ou 'ponerina' (Dinoponera: corpo comprido, cabeça estreita, um nó alto).
    """
    z = 0.17
    cp = cor_pernas or cor
    if tipo == 'atta':
        L.tubo([(0, -0.84, z + 0.04), (0, -0.78, z + 0.06), (0, -0.6, z + 0.1), (0, -0.46, z + 0.1)],
               [(0.13, 0.08), (0.23, 0.13), (0.26, 0.15), (0.16, 0.1)], cor, lados=7)
        L.par(L.cano, (0.12, -0.5, z + 0.18), (0.2, -0.4, z + 0.3), 0.03, cor, lados=3, r2=0)
        for s in (1, -1):
            L.tubo([(s * 0.08, -0.84, z + 0.03), (s * 0.1, -0.94, z + 0.03), (s * 0.03, -1.0, z + 0.02)],
                   [0.03, 0.025, 0], cor, lados=4)
        antena_cotovelo((0.08, -0.82, z + 0.1), (0.24, -0.72, z + 0.32), (0.32, -1.1, z + 0.36), 0.016, cor)
        L.olhos((0.2, -0.7, z + 0.12), 0.025)
        # mesossoma com espinhos
        L.tubo([(0, -0.46, z + 0.06), (0, -0.36, z + 0.12), (0, -0.16, z + 0.08), (0, -0.04, z + 0.06)],
               [(0.07, 0.06), (0.1, 0.09), (0.07, 0.07), (0.05, 0.05)], cor, lados=6)
        L.par(L.cano, (0.05, -0.38, z + 0.18), (0.12, -0.42, z + 0.3), 0.022, cor, lados=3, r2=0)
        L.par(L.cano, (0.04, -0.1, z + 0.12), (0.09, -0.02, z + 0.24), 0.02, cor, lados=3, r2=0)
        # pecíolo de dois nós e gáster
        L.cano((0, -0.04, z + 0.06), (0, 0.04, z + 0.08), 0.04, cor, lados=5)
        L.cano((0, 0.06, z + 0.08), (0, 0.13, z + 0.1), 0.055, cor, lados=5)
        L.tubo([(0, 0.13, z + 0.1), (0, 0.22, z + 0.14), (0, 0.4, z + 0.14), (0, 0.5, z + 0.1)],
               [(0.07, 0.06), (0.14, 0.12), (0.13, 0.11), 0], cor, lados=7)
        pernas = [(-0.4, -0.14, 0.44), (-0.26, 0.0, 0.48), (-0.12, 0.22, 0.52)]
    else:
        L.tubo([(0, -0.88, z + 0.04), (0, -0.82, z + 0.07), (0, -0.62, z + 0.08), (0, -0.52, z + 0.06)],
               [(0.07, 0.05), (0.12, 0.08), (0.12, 0.09), (0.08, 0.07)], cor, lados=6)
        for s in (1, -1):
            L.tubo([(s * 0.06, -0.86, z + 0.03), (s * 0.08, -1.0, z + 0.02), (s * 0.02, -1.08, z + 0.02)],
                   [0.022, 0.018, 0], cor, lados=4)
        antena_cotovelo((0.05, -0.86, z + 0.09), (0.2, -0.82, z + 0.32), (0.3, -1.22, z + 0.3), 0.014, cor)
        L.olhos((0.12, -0.74, z + 0.1), 0.02)
        L.tubo([(0, -0.52, z + 0.06), (0, -0.42, z + 0.1), (0, -0.2, z + 0.1), (0, -0.04, z + 0.06)],
               [(0.07, 0.07), (0.1, 0.1), (0.08, 0.09), (0.05, 0.05)], cor, lados=6)
        # nó alto do pecíolo
        L.tubo([(0, -0.04, z + 0.05), (0, 0.02, z + 0.16), (0, 0.08, z + 0.06)], [0.04, (0.05, 0.03), 0.045], cor,
               lados=5)
        L.tubo([(0, 0.08, z + 0.06), (0, 0.18, z + 0.1), (0, 0.42, z + 0.1), (0, 0.6, z + 0.04)],
               [(0.08, 0.07), (0.15, 0.13), (0.14, 0.12), 0], cor, lados=7)
        pernas = [(-0.44, -0.14, 0.46), (-0.3, 0.02, 0.5), (-0.16, 0.26, 0.56)]
    if brilho:
        L.mancha((0.05, 0.25, z + 0.24), (0.04, 0.08, 0.01), brilho, rot=(0, -20, 0))
    for y, dy, alc in pernas:
        par_perna([(0.04, y, z + 0.02), (alc * 0.5, y + dy * 0.4, z + 0.15), (alc, y + dy, 0.0)], 0.018, cp,
                  lados=3)


def besouro_lucanideo(cor, cor_pronoto=None, mand=1.0, cor_pernas=None, elitro=1.0, largo=1.0):
    """Besouro-tesoura (lucanídeo) em pé: élitros ovais lisos, pronoto largo, cabeça com mandíbulas curvas."""
    z = 0.17
    cp = cor_pernas or cor
    e, w = elitro, largo
    L.tubo([(0, -0.01, z + 0.04), (0, 0.08 * e, z + 0.09), (0, 0.35 * e, z + 0.1), (0, 0.55 * e, z + 0.06),
            (0, 0.66 * e, z + 0.02)],
           [(0.2 * w, 0.08), (0.26 * w, 0.14), (0.26 * w, 0.14), (0.18 * w, 0.1), 0], cor, lados=8)
    L.cano((0, 0.0, z + 0.235), (0, 0.6 * e, z + 0.14), 0.006, 'preto', lados=3)   # sutura dos élitros
    L.tubo([(0, -0.3, z + 0.04), (0, -0.26, z + 0.07), (0, -0.06, z + 0.08), (0, -0.01, z + 0.05)],
           [(0.17, 0.06), (0.24, 0.1), (0.24, 0.11), (0.2, 0.07)], cor_pronoto or cor, lados=8)
    L.tubo([(0, -0.48, z + 0.03), (0, -0.44, z + 0.05), (0, -0.32, z + 0.05), (0, -0.28, z + 0.04)],
           [(0.11, 0.04), (0.17, 0.06), (0.16, 0.06), (0.12, 0.05)], cor, lados=6)
    for s in (1, -1):
        L.tubo([(s * 0.1, -0.46, z + 0.04), (s * 0.18, -0.46 - 0.18 * mand, z + 0.05),
                (s * 0.06, -0.46 - 0.3 * mand, z + 0.04)], [0.035, 0.028, 0], cor, lados=4)
    L.olhos((0.16, -0.42, z + 0.05), 0.02)
    antena_cotovelo((0.12, -0.46, z + 0.06), (0.24, -0.5, z + 0.1), (0.3, -0.66, z + 0.1), 0.01, cor,
                    clava=(0.025, 0.035, 0.02))
    for y, dy, alc in ((-0.2, -0.16, 0.46), (0.02, 0.02, 0.5), (0.22, 0.2, 0.5)):
        par_perna([(0.12, y, z + 0.02), (alc * 0.6, y + dy * 0.4, z + 0.12), (alc, y + dy, 0.0)], 0.022, cp,
                  lados=3)


def egla(cor, cor_escura, palma=1.0, espinhos=0, garra_comp=1.0, cor_garra=None):
    """
    Egla (caranguejo de água doce, Aegla) andando: carapaça alongada e achatada com rostro pontudo, abdome
    dobrado curto com leque da cauda, quelípodos longos para a frente (palma = grossura da mão; espinhos =
    número de espinhos no dorso da mão), três pares de pernas e antenas longas.
    """
    z = 0.17
    cg = cor_garra or cor
    L.tubo([(0, -0.5, z + 0.02), (0, -0.42, z + 0.04), (0, -0.15, z + 0.06), (0, 0.12, z + 0.05), (0, 0.28, z + 0.03)],
           [(0.12, 0.05), (0.2, 0.08), (0.25, 0.1), (0.24, 0.09), (0.18, 0.06)], cor, lados=6)
    L.cano((0, -0.5, z + 0.03), (0, -0.66, z + 0.03), 0.03, cor, lados=4, r2=0)                       # rostro
    L.cano((-0.2, -0.15, z + 0.13), (0.2, -0.15, z + 0.13), 0.008, cor_escura, lados=3)               # sulco
    # abdome em segmentos e leque da cauda
    L.tubo([(0, 0.26, z + 0.02), (0, 0.42, z + 0.0), (0, 0.56, z - 0.03)], [(0.19, 0.05), (0.16, 0.045), (0.12, 0.035)],
           cor, lados=6)
    for y in (0.36, 0.48):
        L.cano((-0.17 + (y - 0.36) * 0.3, y, z + 0.035), (0.17 - (y - 0.36) * 0.3, y, z + 0.035), 0.007,
               cor_escura, lados=3)
    placa([(-0.12, 0.56, z - 0.06), (0.12, 0.56, z - 0.06), (0.16, 0.68, z - 0.08), (-0.16, 0.68, z - 0.08)],
          [(-0.12, 0.56, z - 0.04), (0.12, 0.56, z - 0.04), (0.16, 0.68, z - 0.06), (-0.16, 0.68, z - 0.06)], cor)
    # olhos e antenas
    L.olhos((0.08, -0.5, z + 0.07), 0.025)
    for s in (1, -1):
        L.cano((s * 0.06, -0.52, z + 0.04), (s * 0.38, -1.2, z + 0.06), 0.008, cor_escura, lados=3)
    # quelípodos longos
    gc = garra_comp
    for s in (1, -1):
        base, cot, pul = (s * 0.2, -0.36, z), (s * 0.4, -0.6, z + 0.06), (s * 0.36, -0.86 * gc, z + 0.03)
        ponta = (s * 0.26, -1.36 * gc, z)
        garra(base, cot, pul, ponta, 0.055, cg, cor_dedo=cor_escura, palma=palma, abre=0.25)
        for k in range(espinhos):
            t = 0.1 + 0.5 * k / max(espinhos - 1, 1)
            p = (pul[0] + (ponta[0] - pul[0]) * t, pul[1] + (ponta[1] - pul[1]) * t, pul[2] + 0.05 * palma)
            L.cano(p, (p[0] + s * 0.05, p[1], p[2] + 0.06), 0.014, cor_escura, lados=3, r2=0)
    pernas_caranguejo((-0.2, -0.02, 0.15), 0.22, z, 0.44, 0.1, 0.028, cor)
