"""Tartaruga-de-couro nadando: a maior tartaruga, carapaça de couro preto-azulado sem escudos, com sete quilhas longitudinais, pintas brancas, ponta traseira afilada e nadadeiras dianteiras muito longas."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Dermochelys coriacea'
NOME = 'Tartaruga-de-couro'
NOME_EN = 'Leatherback sea turtle'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.0


def construir():
    t = M.tartaruga('repteis_couro', 'repteis_couro', cor_ventre='cinza_claro', larg=0.6, alt=0.26, afinar=0.75,
                    cab=0.15, nad=0.85, nad_larg=0.2)
    z0 = t['z0']
    M.cabeca_tartaruga(t['cabeca_y'] + 0.02, z0 + 0.06, 0.12, 'repteis_couro', comp=1.1, larg=0.9, alt=0.85)
    no = t['no_casco']
    # sete quilhas: a central e três de cada lado, que convergem na ponta traseira
    for k in (-3, -2, -1, 0, 1, 2, 3):
        pts = []
        for y in (-0.44, -0.25, 0.0, 0.22, 0.4, 0.49):
            ex = 0.3 * (1 - 0.75 * max(0, y / 0.5))
            x = k / 3.6 * ex * (0.95 if abs(k) < 3 else 0.9)
            p, n = no(x, y, 0.0)
            pts.append(tuple(p))
        L.tubo(pts, [0.016] * 5 + [0.006], 'repteis_couro', lados=3, nome='quilha')
    # pintas brancas na carapaça e nas nadadeiras
    rnd = random.Random(5)
    for _ in range(26):
        y = rnd.uniform(-0.4, 0.4)
        ex = 0.3 * (1 - 0.75 * max(0, y / 0.5))
        p, n = no(rnd.uniform(-0.85, 0.85) * ex, y, 0.003)
        M.placa(p, n, (0, 1, 0), (0.012, 0.014, 0.004), 'cinza_claro')
    M.placa((0, t['cabeca_y'] - 0.02, z0 + 0.155), (0, -0.2, 1), (0, -1, 0), (0.02, 0.02, 0.005), 'pele_rosa')


L.principal(__file__, construir)
