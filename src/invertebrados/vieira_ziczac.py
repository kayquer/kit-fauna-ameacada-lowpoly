"""Vieira entreaberta no fundo: valva de baixo funda e clara, valva de cima plana castanho-avermelhada com faixas brancas em zigue-zague, costelas em leque e orelhas na charneira."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Euvola ziczac'
NOME = 'Vieira'
NOME_EN = 'Zigzag scallop'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    vr, cl = 'invertebrados_vieira', 'invertebrados_vieira_clara'

    def cima(i, j):
        return cl if (j + (i % 2)) % 3 == 1 else vr

    def baixo(i, j):
        return 'coral' if j == 4 else cl
    # valva de baixo (abaulada para baixo) e valva de cima (plana), aberta ~11°
    M.leque(1.0, 110, 14, 5, 0.26, 0.025, baixo, pos=(0, 0.5, 0.3), sinal=-1)
    M.leque(1.0, 110, 14, 5, 0.06, 0.02, cima, pos=(0, 0.5, 0.31), rot=(-11, 0, 0), sinal=1)
    # orelhas da charneira
    for s in (1, -1):
        M.placa([(0, 0.5, 0.3), (s * 0.24, 0.48, 0.3), (s * 0.22, 0.32, 0.3), (s * 0.04, 0.36, 0.3)],
                [(0, 0.5, 0.33), (s * 0.24, 0.48, 0.33), (s * 0.22, 0.32, 0.33), (s * 0.04, 0.36, 0.33)], vr)


L.principal(__file__, construir)
