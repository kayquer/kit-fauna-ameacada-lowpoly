"""
Moldes dos répteis (lote repteis): tartarugas marinhas, serpentes (enroladas ou em S), lagartos, anfisbenas e
cobras-cegas. Uso nos scripts: `from _moldes import repteis as M`.

Convenções do molde: cabeça para -Y, z para cima, unidades livres (lib.exportar normaliza).
"""
import math

from mathutils import Matrix, Vector

import lib as L

L.PALETA.update({
    # tartarugas marinhas
    'repteis_casco_verde': '#6d6a3c',     # carapaça oliva-amarronzada da tartaruga-verde
    'repteis_pele_verde': '#7a6a4c',
    'repteis_raio_claro': '#a99a5e',
    'repteis_escudo_verde': '#86804c',
    'repteis_ambar': '#c98a32',           # escudos âmbar da tartaruga-de-pente
    'repteis_ambar_escuro': '#5a3418',
    'repteis_oliva': '#7b7a5a',           # tartaruga-oliva, cinza-oliva
    'repteis_oliva_pele': '#8d8a72',
    'repteis_couro': '#2a2f38',           # tartaruga-de-couro, preto-azulado
    'repteis_plastrao': '#efe0aa',
    'repteis_cabecuda': '#a0582c',        # carapaça castanho-avermelhada da tartaruga-cabeçuda
    'repteis_cabecuda_escudo': '#7c4220',
    'repteis_pele_cabecuda': '#c8965a',   # pele amarelo-amarronzada da cabeçuda
    # cágados de água doce
    'repteis_cagado': '#4a4436',          # carapaça escura do cágado-de-hogei
    'repteis_cagado_pele': '#6e6a5a',
    # serpentes
    'repteis_jararaca': '#8d7a5c',
    'repteis_jararaca_escuro': '#3e3026',
    'repteis_jararaca_clara': '#cbbb98',
    'repteis_cinza_ilha': '#5d5b55',      # jararaca-das-alcatrazes
    'repteis_oliva_cobra': '#8a8248',
    'repteis_amarelo_cobra': '#d8b53a',
    'repteis_oliva_amarelo': '#b3a04a',   # cobra-d'água-grande-do-tocantins
    'repteis_tijolo': '#9a4a32',          # cobras-da-terra avermelhadas
    'repteis_coral': '#d8452c',
    'repteis_amarelo_jiboia': '#c9a347',
    # lagartos
    'repteis_areia': '#c8b68c',           # lagartixas das dunas
    'repteis_areia_escura': '#8f7f5e',
    'repteis_areia_clara': '#eee6cf',     # lagartinho-branco-da-areia
    'repteis_calango': '#7f7563',
    'repteis_calango_escuro': '#4a4237',
    'repteis_bronze': '#8a6a3e',
    'repteis_verde_lagarto': '#7fae3c',
    'repteis_azul_lagarto': '#3b78c4',
    'repteis_rosa_verme': '#dba49c',      # anfisbenas e cobras-cegas rosadas
    'repteis_rosa_anel': '#b9817a',
    'repteis_preto_brilho': '#1a1a20',
})

CIMA = Vector((0, 0, 1))


# --- utilitários ----------------------------------------------------------------------------------------------

def _graus(e):
    return tuple(math.degrees(a) for a in e)


def placa(pos, normal, frente, tam, cor):
    """Mancha (octaedro achatado) deitada numa superfície: normal = eixo z local, frente = eixo y local."""
    z = Vector(normal).normalized()
    y = Vector(frente)
    y = (y - z * y.dot(z))
    if y.length < 1e-6:
        y = Vector((0, 1, 0)) - z * z.y
    y.normalize()
    x = y.cross(z)
    m = Matrix((x, y, z)).transposed()
    return L.mancha(tuple(pos), tam, cor, rot=_graus(m.to_euler('XYZ')))


def deformar(ob, fn):
    """Aplica fn(Vector) → Vector a cada vértice de uma peça já criada (afinar cascos, entortar cabeças)."""
    for v in ob.data.vertices:
        v.co = fn(v.co.copy())
    return ob


def placa_z(perfil, espessura, pos, cor, rot=(0, 0, 0), espelho=False):
    """Placa horizontal (perfil em x, y) — nadadeiras e patas achatadas. espelho=True espelha em X (lado -X)."""
    if espelho:
        perfil = [(-x, y) for x, y in reversed(perfil)]
        pos = (-pos[0], pos[1], pos[2])
        rot = (rot[0], -rot[1], -rot[2])
    return L.prisma(perfil, espessura, pos, cor, eixo='Z', rot=rot)


class Trilha:
    """Caminho de um corpo (lista de pontos com raios (rx, rz)) amostrado por fração do comprimento."""

    def __init__(self, pontos, raios):
        self.p = [Vector(p) for p in pontos]
        self.r = [(r, r) if isinstance(r, (int, float)) else tuple(r) for r in raios]
        self.s = [0.0]
        for a, b in zip(self.p, self.p[1:]):
            self.s.append(self.s[-1] + (b - a).length)
        self.total = self.s[-1]

    def em(self, f):
        """(pos, direção cabeça→cauda, (rx, rz)) na fração f do comprimento."""
        alvo = max(0.0, min(1.0, f)) * self.total
        for i in range(len(self.p) - 1):
            if self.s[i + 1] >= alvo or i == len(self.p) - 2:
                seg = self.s[i + 1] - self.s[i]
                t = 0 if seg < 1e-9 else (alvo - self.s[i]) / seg
                pos = self.p[i].lerp(self.p[i + 1], t)
                d = (self.p[i + 1] - self.p[i]).normalized()
                ra, rb = self.r[i], self.r[i + 1]
                return pos, d, (ra[0] + (rb[0] - ra[0]) * t, ra[1] + (rb[1] - ra[1]) * t)
        return self.p[-1], (self.p[-1] - self.p[-2]).normalized(), self.r[-1]

    @staticmethod
    def quadro(d):
        lado = d.cross(CIMA)
        if lado.length < 1e-4:
            lado = d.cross(Vector((0, 1, 0)))
        lado.normalize()
        return lado, lado.cross(d).normalized()

    def superficie(self, f, ang, folga=1.0):
        """Ponto e normal na pele, no ângulo `ang` (0 = lado +X do corpo, 90 = dorso, 180 = lado -X)."""
        pos, d, (rx, rz) = self.em(f)
        lado, cima = self.quadro(d)
        a = math.radians(ang)
        p = pos + lado * (math.cos(a) * rx * folga) + cima * (math.sin(a) * rz * folga)
        n = (lado * (math.cos(a) / max(rx, 1e-6)) + cima * (math.sin(a) / max(rz, 1e-6))).normalized()
        return p, n, d


def mancha_em(tr, f, ang, tam, cor, folga=0.9):
    p, n, d = tr.superficie(f, ang, folga)
    return placa(p, n, d, tam, cor)


def faixa_em(tr, f, larg, cor, folga=1.12, lados=6):
    """Anel (luva aberta, 2·lados tris) em volta do corpo: faixas e anéis transversais."""
    pos, d, (rx, rz) = tr.em(f)
    return L.tubo([tuple(pos - d * larg / 2), tuple(pos + d * larg / 2)], [(rx * folga, rz * folga)] * 2, cor,
                  lados=lados, pontas=False, nome='faixa')


def listra(tr, f0, f1, ang, larg, cor, n=6, folga=0.97):
    """Listra longitudinal fina (tubo de 3 lados) colada à pele, de f0 a f1 no ângulo `ang`."""
    pts, rs = [], []
    for i in range(n):
        f = f0 + (f1 - f0) * i / (n - 1)
        p, nrm, d = tr.superficie(f, ang, folga)
        _, _, (rx, rz) = tr.em(f)
        pts.append(tuple(p))
        rs.append(larg)
    rs[-1] = rs[-1] * 0.4
    return L.tubo(pts, [(r, r * 0.55) for r in rs], cor, lados=3, nome='listra')


# --- serpentes ------------------------------------------------------------------------------------------------

def caminho_enrolado(raio, r_int=None, voltas=1.7, passo=None, alt=None, n_volta=12):
    """
    Serpente enrolada em espiral no chão, cauda por fora, com o pescoço erguido saindo do centro e a cabeça
    pousada sobre as voltas, virada para -Y. Devolve os pontos da cabeça para a cauda.
    """
    r_int = r_int or raio * 3.2
    passo = passo or raio * 2.2
    alt = alt or raio * 2.6
    pts = []
    n = int(voltas * n_volta)
    for i in range(n + 1):
        a = 2 * math.pi * voltas * i / n
        r = r_int + passo * a / (2 * math.pi)
        pts.append((r * math.cos(a), r * math.sin(a), raio))
    # pescoço: continua a espiral para dentro (sentido horário) subindo em rampa suave, e a cabeça fica alta e na
    # horizontal sobre o vão central, bem acima das voltas; depois tudo gira para a cabeça apontar para -Y
    h = raio + alt * 1.4
    pescoco = []
    n_p = 7
    for k in range(n_p, 0, -1):
        t = k / n_p
        a = -math.radians(165) * t
        r = r_int * (1 - 0.5 * t)
        s = min(1.0, t / 0.75)
        z = raio + (h - raio) * (s * s * (3 - 2 * s))
        pescoco.append((r * math.cos(a), r * math.sin(a), z))
    tudo = pescoco + pts
    d = Vector(tudo[0]) - Vector(tudo[1])
    giro = math.atan2(-1, 0) - math.atan2(d.y, d.x)
    c, s_ = math.cos(giro), math.sin(giro)
    return [(x * c - y * s_, x * s_ + y * c, z) for x, y, z in tudo]


def caminho_s(comp, amp, ondas=1.5, raio=0.03, n=26, fase=0.0, ergue=0.0):
    """Serpente em S no chão ao longo de +Y (cabeça em y = 0, para -Y). `ergue` levanta a cabeça."""
    pts = []
    for i in range(n):
        t = i / (n - 1)
        env = 0.55 + 0.45 * min(1.0, t / 0.25)
        x = amp * math.sin(2 * math.pi * ondas * t + fase) * env
        z = raio + (ergue * (1 - t / 0.15) if t < 0.15 else 0)
        pts.append((x, t * comp, z))
    return pts


def perfil_raios(n, raio, pescoco=0.65, cauda=0.18, ponta=0.0, rz=1.0):
    """Raios ao longo de uma serpente: pescoço mais fino, corpo cheio e cauda afinando até a ponta."""
    rs = []
    for i in range(n):
        t = i / (n - 1)
        if t < 0.12:
            f = pescoco + (1 - pescoco) * t / 0.12
        elif t < 1 - cauda:
            f = 1.0
        else:
            f = max(ponta, 1 - (t - (1 - cauda)) / cauda * (1 - ponta))
        rs.append((raio * f, raio * f * rz))
    rs[-1] = (raio * ponta, raio * ponta * rz)
    return rs


def cabeca_serpente(pos, d, comp, larg, alt, cor, base=0.75, ponta=0.45, olho=None, cor_olho='olho', baixar=0.0):
    """Cabeça em 3 anéis ao longo de d (triangular de víbora com larg alta, ou estreita de colubrídeo)."""
    d = Vector(d).normalized()
    d.z -= baixar
    d.normalize()
    p0 = Vector(pos) - d * comp * 0.1
    p1 = Vector(pos) + d * comp * 0.45
    p2 = Vector(pos) + d * comp
    L.tubo([tuple(p0), tuple(p1), tuple(p2)], [(larg * base, alt * base), (larg, alt), (larg * ponta, alt * ponta)],
           cor, lados=6, nome='cabeca')
    lado, cima = Trilha.quadro(d)
    if olho:
        for s in (1, -1):
            L.olhos(tuple(Vector(pos) + d * comp * 0.55 + lado * (s * larg * 0.82) + cima * (alt * 0.45)), olho,
                    cor=cor_olho, simetrico=False)
    return {'meio': p1, 'lado': lado, 'cima': cima, 'd': d, 'comp': comp, 'larg': larg, 'alt': alt,
            'base': Vector(pos)}


def faixa_olho(cab, cor, larg=0.22, alt=0.0):
    """Faixa escura do olho para trás, nos dois lados da cabeça (pós-ocular das jararacas)."""
    for s in (1, -1):
        p = cab['meio'] + cab['lado'] * (s * cab['larg'] * 0.8) + cab['cima'] * (cab['alt'] * alt)             + cab['d'] * cab['comp'] * 0.04
        placa(p, cab['lado'] * s, -cab['d'], (cab['alt'] * larg, cab['comp'] * 0.16, cab['alt'] * 0.16), cor)


def topo_cabeca(cab, cor, tam=(0.6, 0.5), avanco=0.0):
    """Placa colorida no alto da cabeça (capuz escuro, mancha da nuca)."""
    p = cab['meio'] + cab['cima'] * (cab['alt'] * 0.92) + cab['d'] * (cab['comp'] * avanco)
    placa(p, cab['cima'], cab['d'], (cab['larg'] * tam[0], cab['comp'] * tam[1], cab['alt'] * 0.15), cor)


def serpente(pontos, raio, cor, cabeca='colubrideo', cor_cabeca=None, olho=True, rz=1.0, pescoco=0.65,
             cauda=0.18, ponta=0.0, lados=6):
    """
    Corpo de serpente (tubo) pelos `pontos` (da cabeça para a cauda) + cabeça. cabeca: 'vibora' (triangular,
    larga atrás), 'colubrideo' (estreita), 'boide', 'cega' (rombuda, olho minúsculo), 'anfisbena', 'pa'
    (focinho em pá das Leposternon). Devolve (Trilha, dados da cabeça).
    """
    rs = perfil_raios(len(pontos), raio, pescoco=pescoco, cauda=cauda, ponta=ponta, rz=rz)
    L.tubo(pontos, rs, cor, lados=lados, nome='corpo')
    tr = Trilha(pontos, rs)
    p0, p1 = Vector(pontos[0]), Vector(pontos[1])
    d = (p0 - p1).normalized()
    cc = cor_cabeca or cor
    r = raio
    if cabeca == 'vibora':
        info = cabeca_serpente(p0, d, r * 3.3, r * 1.75, r * 0.95, cc, base=0.6, ponta=0.42,
                               olho=r * 0.32 if olho else None)
    elif cabeca == 'boide':
        info = cabeca_serpente(p0, d, r * 2.8, r * 1.35, r * 0.95, cc, base=0.7, ponta=0.5,
                               olho=r * 0.3 if olho else None)
    elif cabeca == 'cega':
        info = cabeca_serpente(p0, d, r * 1.3, r * 1.0, r * 0.95 * rz, cc, base=1.0, ponta=0.7,
                               olho=r * 0.18 if olho else None)
    elif cabeca == 'anfisbena':
        info = cabeca_serpente(p0, d, r * 1.5, r * 1.0, r * 0.95 * rz, cc, base=1.0, ponta=0.6, olho=None)
    elif cabeca == 'pa':
        info = cabeca_serpente(p0, d, r * 2.0, r * 1.0, r * 0.9 * rz, cc, base=1.0, ponta=0.5, olho=None, baixar=0.25)
    else:
        info = cabeca_serpente(p0, d, r * 2.6, r * 1.2, r * 0.9, cc, base=0.85, ponta=0.55,
                               olho=r * 0.3 if olho else None)
    return tr, info


def cauda_ponta(tr, cor, frac=0.1):
    """Recobre o fim da cauda com outra cor (ponta amarela, ponta escura)."""
    pts, rs = [], []
    for i in range(4):
        f = 1 - frac + frac * i / 3
        p, d, (rx, rz) = tr.em(f)
        pts.append(tuple(p))
        rs.append((rx * 1.08, rz * 1.08))
    rs[-1] = (0, 0)
    return L.tubo(pts, rs, cor, lados=6, nome='ponta_cauda')


def desenho(tr, tipo, cor, n=12, f0=0.06, f1=0.9, tam=1.0, cor2=None):
    """
    Desenhos do dorso de serpentes e anfisbenas:
    'dorso' = manchas no meio do dorso; 'trapezios' = pares de manchas triangulares nos flancos (jararacas);
    'faixas' = anéis transversais; 'pintas' = duas fileiras de pintas; 'sela' = manchas largas que descem
    pelos flancos (jiboias).
    """
    for i in range(n):
        f = f0 + (f1 - f0) * (i + 0.5) / n
        _, _, (rx, rz) = tr.em(f)
        r = (rx + rz) / 2
        if tipo == 'dorso':
            mancha_em(tr, f, 90, (r * 0.55 * tam, r * 0.9 * tam, r * 0.17), cor)
        elif tipo == 'trapezios':
            for ang in (35, 145):
                mancha_em(tr, f, ang, (r * 0.5 * tam, r * 1.1 * tam, r * 0.16), cor)
            if cor2:
                mancha_em(tr, f + (f1 - f0) / n / 2, 90, (r * 0.28, r * 0.3, r * 0.16), cor2)
        elif tipo == 'faixas':
            faixa_em(tr, f, r * 1.2 * tam, cor)
        elif tipo == 'pintas':
            for ang in (60, 120):
                mancha_em(tr, f + (0.5 / n if ang == 120 else 0) * (f1 - f0), ang,
                          (r * 0.32 * tam, r * 0.38 * tam, r * 0.16), cor)
        elif tipo == 'sela':
            mancha_em(tr, f, 90, (r * 0.6 * tam, r * 1.1 * tam, r * 0.17), cor)
            for ang in (20, 160):
                mancha_em(tr, f, ang, (r * 0.45 * tam, r * 0.6 * tam, r * 0.16), cor)


# --- lagartos -------------------------------------------------------------------------------------------------

def lagarto(cor, cor_cabeca=None, cor_cauda=None, larg=0.12, alt=0.085, cab_comp=0.25, cab_larg=0.105, cab_alt=0.08,
            focinho=0.45, cauda=1.4, curva=0.25, erguido=0.0, perna=1.0, perna_r=0.03, patas=4, pes='normal',
            olho=0.018, cor_olho='olho', cor_pata=None):
    """
    Lagarto apoiado no chão (cabeça para -Y, focinho em y = 0, cloaca em y = 1: comprimento rostro-cloacal 1).
    Partes separadas para poderem ter cores próprias: cabeça, tronco e cauda. erguido levanta a frente (pose
    de calango sobre as patas dianteiras). perna escala as patas (0 = sem patas); patas=2 só as traseiras.
    pes: 'normal', 'geco' (pontas largas), 'mini'. Devolve dict com as Trilhas 'tronco' e 'cauda' e a cabeça.
    """
    zc = alt * 1.15 + (0.04 * perna)
    zf = zc + erguido
    cc = cor_cabeca or cor
    ct = cor_cauda or cor
    cp = cor_pata or cor
    # cabeça: focinho, olhos, nuca, pescoço
    hz = zf + erguido * 0.25
    cab_pts = [(0, 0, hz - cab_alt * 0.25), (0, cab_comp * 0.45, hz), (0, cab_comp * 0.85, hz + cab_alt * 0.05),
               (0, cab_comp * 1.15, zf)]
    cab_rs = [(cab_larg * focinho, cab_alt * focinho * 0.8), (cab_larg * 0.9, cab_alt * 0.85), (cab_larg, cab_alt),
              (larg * 0.75, alt * 0.8)]
    L.tubo(cab_pts, cab_rs, cc, lados=6, nome='cabeca')
    # tronco
    y0 = cab_comp * 1.1
    tr_pts = [(0, y0, zf), (0, 0.38, zc + erguido * 0.75), (0, 0.62, zc + erguido * 0.35), (0, 0.86, zc),
              (0, 1.0, zc - alt * 0.15)]
    tr_rs = [(larg * 0.75, alt * 0.8), (larg, alt), (larg * 1.08, alt * 1.02), (larg * 0.92, alt * 0.9),
             (larg * 0.62, alt * 0.62)]
    L.tubo(tr_pts, tr_rs, cor, lados=6, nome='tronco')
    # cauda: desce até o chão e curva para o lado
    n = 6
    cd_pts, cd_rs = [], []
    for i in range(n):
        t = i / (n - 1)
        r = larg * 0.66 * (1 - t) ** 1.2
        rz = alt * 0.66 * (1 - t) ** 1.2
        z = max(rz, (zc - alt * 0.15) * (1 - t * 2.5)) if t < 0.4 else rz
        z = max(z, 0.004)
        cd_pts.append((curva * t * t, 1.0 + cauda * t, z))
        cd_rs.append((r, rz))
    cd_rs[-1] = (0, 0)
    cd_pts[-1] = (cd_pts[-1][0], cd_pts[-1][1], 0.006)
    L.tubo(cd_pts, cd_rs, ct, lados=6, nome='cauda')
    # patas: tubos de 3 pontos (ombro → cotovelo → mão), espalhadas como as de lagarto
    if perna > 0:
        lista = []
        if patas == 4:
            lista.append(('frente', 0.4, zc + erguido * 0.72))
        lista.append(('tras', 0.88, zc))
        for tipo, y, z in lista:
            for s in (1, -1):
                if tipo == 'frente':
                    pa = (s * larg * 0.75, y, z - alt * 0.2)
                    pb = (s * (larg * 0.75 + 0.08 * perna), y - 0.02, z - alt * 0.35)
                    pc = (s * (larg * 0.75 + 0.1 * perna), y - 0.05 * perna, 0.012)
                else:
                    pa = (s * larg * 0.7, y, z - alt * 0.2)
                    pb = (s * (larg * 0.7 + 0.11 * perna), y - 0.05 * perna, z - alt * 0.3)
                    pc = (s * (larg * 0.7 + 0.14 * perna), y + 0.05 * perna, 0.012)
                rr = perna_r * (0.6 + 0.4 * perna)
                L.tubo([pa, pb, pc], [rr * 1.25, rr * 0.85, rr * 0.6], cp, lados=4, nome='pata')
                if pes != 'nenhum':
                    k = {'geco': 1.5, 'mini': 0.6}.get(pes, 1.0) * perna
                    rot_z = -20 * s if tipo == 'frente' else 30 * s
                    L.mancha((pc[0] + s * 0.015 * k, pc[1] + (-0.02 if tipo == 'frente' else 0.02) * k, 0.006),
                             (0.03 * k, 0.035 * k, 0.006), cp, rot=(0, 0, rot_z))
    if olho:
        L.olhos((cab_larg * 0.82, cab_comp * 0.42, hz + cab_alt * 0.38), olho, cor=cor_olho)
    return {
        'cabeca': Trilha(cab_pts, cab_rs),
        'tronco': Trilha(tr_pts, tr_rs),
        'cauda': Trilha(cd_pts, cd_rs),
        'zf': zf, 'hz': hz, 'cab_comp': cab_comp, 'cab_alt': cab_alt, 'cab_larg': cab_larg,
    }


def garganta(c, cor, larg=0.7, comp=0.35, y=0.8):
    """Placa sob a garganta/peito (papo preto ou azul dos machos), visível na pose erguida."""
    p = (0, c['cab_comp'] * y, c['hz'] - c['cab_alt'] * 0.8)
    return placa(p, (0, 0.25, -1), (0, 1, 0), (c['cab_larg'] * larg, c['cab_comp'] * comp, c['cab_alt'] * 0.25), cor)


def espinhos(tr, f0, f1, n, alt, cor, ang=90, raio=None):
    """Fileira de espinhos cônicos (3 lados) saindo da pele: cristas e coroas de escamas pontudas."""
    for i in range(n):
        f = f0 + (f1 - f0) * (i + 0.5) / n
        p, nrm, d = tr.superficie(f, ang, 0.9)
        r = raio or alt * 0.4
        L.cano(tuple(p), tuple(p + nrm * alt - d * alt * 0.5), r, cor, lados=3, r2=0, nome='espinho')


def faixas_dorso(tr, n, cor, f0=0.05, f1=0.95, larg=0.6, comp=0.35, angs=(90,)):
    """Barras transversais no dorso (calangos, gecos): placas largas e curtas."""
    for i in range(n):
        f = f0 + (f1 - f0) * (i + 0.5) / n
        _, _, (rx, rz) = tr.em(f)
        for ang in angs:
            mancha_em(tr, f, ang, (rx * larg, (tr.total / n) * comp, rz * 0.2), cor)


def pintas(tr, n, cor, tam, angs=(30, 60, 90, 120, 150), f0=0.05, f1=0.95, semente=1):
    """Pintas espalhadas regularmente (grade alternada) numa Trilha."""
    k = 0
    for i in range(n):
        f = f0 + (f1 - f0) * (i + 0.5) / n
        for j, ang in enumerate(angs):
            if (i + j + semente) % 2 == 0:
                mancha_em(tr, f, ang, (tam, tam * 1.2, tam * 0.4), cor)
                k += 1
    return k


# --- tartarugas marinhas --------------------------------------------------------------------------------------

def tartaruga(cor_casco, cor_pele, cor_ventre='repteis_plastrao', larg=0.82, alt=0.32, comp=1.0, afinar=0.25,
              cab=0.16, cab_comp=1.25, nad=0.62, nad_larg=0.16, lados=12):
    """
    Tartaruga marinha nadando (carapaça de comp 1 centrada em y = 0, cabeça para -Y). Devolve uma função
    no_casco(x, y) → (pos, normal) para pôr escudos e manchas, e dados úteis.
    """
    z0 = 0.16
    casco = L.cupula(0.5, (0, 0, z0), cor_casco, lados=lados, aneis=3, escala=(larg, comp, alt / 0.5))

    def afina(v):
        t = (v.y / (comp * 0.5))
        if t > 0:
            v.x *= 1 - afinar * t
        return v
    deformar(casco, afina)
    # plastrão
    oct8 = [(math.cos(2 * math.pi * k / 8 + math.pi / 8) * larg * 0.4, math.sin(2 * math.pi * k / 8 + math.pi / 8)
             * comp * 0.44) for k in range(8)]
    L.prisma(oct8, 0.07, (0, 0.02, z0 - 0.02), cor_ventre, eixo='Z')
    # pescoço e cabeça
    L.tubo([(0, -comp * 0.3, z0 + 0.04), (0, -comp * 0.52, z0 + 0.05)], [(cab * 0.6, cab * 0.45)] * 2, cor_pele,
           lados=6, nome='pescoco')
    hy = -comp * 0.5 - cab * cab_comp * 0.55
    # nadadeiras dianteiras longas e traseiras curtas
    fr = [(0, -nad_larg * 0.5), (nad * 0.45, -nad_larg * 0.8), (nad * 0.9, -nad_larg * 0.2), (nad, 0.05),
          (nad * 0.55, nad_larg * 0.1), (0, nad_larg * 0.5)]
    for esp in (False, True):
        placa_z(fr, 0.03, (larg * 0.38, -comp * 0.24, z0 + 0.02), cor_pele, rot=(0, 10, 20), espelho=esp)
        placa_z([(0, -0.06), (0.16, -0.02), (0.2, 0.08), (0.05, 0.08)], 0.025,
                (larg * 0.25, comp * 0.36, z0 + 0.01), cor_pele, rot=(0, 6, 30), espelho=esp)
    # cauda curta
    L.cano((0, comp * 0.46, z0 + 0.02), (0, comp * 0.56, z0 - 0.01), 0.03, cor_pele, lados=4, r2=0)

    def no_casco(x, y, elev=0.0):
        ex = larg * 0.5 * (1 - afinar * max(0, y / (comp * 0.5)))
        ey = comp * 0.5
        ez = alt
        q = 1 - (x / ex) ** 2 - (y / ey) ** 2
        q = max(q, 0.02)
        z = z0 + ez * math.sqrt(q)
        n = Vector((x / ex ** 2, y / ey ** 2, (z - z0) / ez ** 2)).normalized()
        return Vector((x, y, z)) + n * elev, n

    return {'no_casco': no_casco, 'z0': z0, 'cabeca_y': hy}


def cabeca_tartaruga(y, z, r, cor, comp=1.25, larg=0.9, alt=0.8, bico=None, olho=0.025):
    """Cabeça de tartaruga (elipsoide) com bico opcional em cone; olhos dos lados."""
    L.esfera(r, (0, y, z), cor, escala=(larg, comp, alt))
    if bico:
        cor_b, comp_b, curva = bico
        L.cano((0, y - r * comp * 0.8, z - r * 0.15), (0, y - r * comp * 0.8 - comp_b, z - r * 0.15 - curva),
               r * 0.32, cor_b, lados=4, r2=0)
    L.olhos((r * larg * 0.78, y - r * comp * 0.35, z + r * alt * 0.3), olho)
