"""Estrela-de-nove-braços deitada: nove braços longos, finos e achatados, cinza-arroxeada com faixa escura no meio de cada braço e margens claras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Luidia senegalensis'
NOME = 'Estrela-de-nove-braços'
NOME_EN = 'Nine-armed sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    pos = M.estrela(9, 1.0, 'invertebrados_cinza_estrela', larg=0.075, alt=0.03, disco=0.2, cor_borda='bege',
                    borda=0.03, lados=4, cor_disco='grafite')
    for i in range(9):
        for t in (0.12, 0.38, 0.64):
            p = pos(i, t)
            L.mancha((p[0], p[1], p[2] + 0.004), (0.035, 0.035, 0.008), 'grafite')


L.principal(__file__, construir)
