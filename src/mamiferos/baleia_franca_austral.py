"""Baleia-franca-austral nadando: baleia preta e roliça sem nadadeira dorsal, cabeça enorme de boca arqueada com calosidades brancas, peitorais largas como remos e mancha branca na barriga."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Eubalaena australis'
NOME = 'Baleia-franca-austral'
NOME_EN = 'Southern right whale'
CATEGORIA = 'EN'
TAMANHO_REAL = 15.0


def construir():
    cor = 'preto'
    perfil = [(-1.0, 0.42, 0.05, 0.04), (-0.9, 0.42, 0.14, 0.12), (-0.6, 0.38, 0.27, 0.27), (-0.15, 0.37, 0.32, 0.32),
              (0.3, 0.36, 0.24, 0.24), (0.62, 0.34, 0.08, 0.08), (0.8, 0.33, 0.035, 0.035)]
    M.corpo_aquatico(perfil, cor)
    # lábio inferior arqueado (boca curva enorme)
    for sx in (1, -1):
        L.tubo([(0.05 * sx, -0.95, 0.36), (0.16 * sx, -0.8, 0.24), (0.22 * sx, -0.55, 0.22), (0.24 * sx, -0.4, 0.3)],
               [(0.03, 0.04), (0.06, 0.09), (0.06, 0.1), (0.03, 0.05)], cor, lados=5)
    # calosidades brancas no rostro, sobre os olhos e no queixo
    for pos, tam in (((0, -0.98, 0.45), (0.04, 0.04, 0.03)), ((0, -0.88, 0.535), (0.045, 0.06, 0.02)),
                     ((0, -0.76, 0.58), (0.035, 0.04, 0.015)), ((0.12, -0.7, 0.48), (0.035, 0.03, 0.02)),
                     ((-0.12, -0.7, 0.48), (0.035, 0.03, 0.02)), ((0.1, -0.92, 0.29), (0.025, 0.04, 0.02)),
                     ((-0.1, -0.92, 0.29), (0.025, 0.04, 0.02))):
        L.mancha(pos, tam, 'creme', rot=(-25, 0, 0))
    # mancha branca na barriga
    L.mancha((0, -0.1, 0.05), (0.13, 0.18, 0.02), 'branco')
    M.peitorais((0.27, -0.45, 0.22), 0.26, 0.15, cor, cai=35, recua=30, esp=0.02, forma='remo')
    M.caudal((0, 0.78, 0.33), 0.62, 0.22, cor, esp=0.02)
    L.olhos((0.235, -0.62, 0.3), 0.014)


L.principal(__file__, construir)
