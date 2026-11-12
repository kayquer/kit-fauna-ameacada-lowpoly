"""Guaiamum em pé: caranguejo-terrestre de carapaça azul-arroxeada muito abaulada, olhos em pedúnculos, pernas lilás e uma garra enorme esbranquiçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Cardisoma guanhumi'
NOME = 'Guaiamum'
NOME_EN = 'Blue land crab'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.3


def construir():
    az, li, gc = 'invertebrados_azul_guaiamum', 'invertebrados_lilas_guaiamum', 'invertebrados_garra_clara'
    z = 0.36
    # carapaça larga e alta (frente em −Y)
    L.tubo([(0, -0.36, z), (0, -0.3, z + 0.03), (0, -0.05, z + 0.05), (0, 0.2, z + 0.03), (0, 0.32, z - 0.01)],
           [(0.3, 0.1), (0.42, 0.17), (0.46, 0.2), (0.38, 0.16), (0.2, 0.08)], az, lados=8)
    L.tubo([(0, -0.3, z - 0.12), (0, 0.22, z - 0.12)], [(0.3, 0.06), (0.24, 0.05)], li, lados=6)   # ventre
    # olhos em pedúnculo
    for s in (1, -1):
        L.cano((s * 0.13, -0.33, z + 0.06), (s * 0.18, -0.42, z + 0.2), 0.022, az, lados=4)
    L.olhos((0.18, -0.42, z + 0.22), 0.035)
    # garra enorme à direita, garra pequena à esquerda
    M.garra((0.3, -0.26, z - 0.04), (0.56, -0.44, z), (0.6, -0.72, z - 0.02), (0.5, -1.2, z - 0.06), 0.1, gc,
            palma=1.35, abre=0.3)
    M.garra((-0.28, -0.28, z - 0.06), (-0.42, -0.44, z - 0.04), (-0.38, -0.58, z - 0.08), (-0.24, -0.78, z - 0.12),
            0.05, li, cor_dedo=gc, abre=0.25)
    # quatro pares de pernas andadeiras
    M.pernas_caranguejo((-0.12, 0.02, 0.15, 0.27), 0.38, z - 0.04, 0.56, 0.12, 0.05, li)


L.principal(__file__, construir)
