"""Raia (de Colares) pousada no fundo: disco em losango cinza-pardo liso, sem manchas, focinho anguloso, ventre claro e cauda em chicote longa com ferrão e prega por baixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Fontitrygon colarensis'
NOME = 'Raia'
NOME_EN = 'Colares stingray'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.5


def construir():
    meio = M.meio_losango(1.0, 1.05, ponta_y=-0.03, bojo=-0.01, focinho=0.07, bojo_tras=0.02, pelvica=False)
    d = M.disco(meio, 0.09, 'cinza_pardo', anel=0.45, centro=(0, -0.05))
    d.olhos(0.065, -0.2, 0.016)
    M.cauda_chicote(0.45, 1.25, 0.03, 'cinza_pardo', ferrao='pinta')
    # prega da pele por baixo da cauda
    L.lamina([(0, 0), (0.1, -0.025), (0.35, -0.02), (0.42, 0)], 0.01, M.c('cinza_pardo'), pos=(0, 0.75, -0.005))


L.principal(__file__, construir)
