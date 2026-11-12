"""Estrela-do-mar deitada: cinco braços achatados e pontudos, dorso roxo-azulado e moldura larga de placas marginais laranja."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Astropecten articulatus'
NOME = 'Estrela-do-mar'
NOME_EN = 'Royal sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.15


def construir():
    pos = M.estrela(5, 1.0, 'invertebrados_roxo_estrela', larg=0.15, alt=0.05, disco=0.24, cor_borda='laranja',
                    borda=0.07, lados=4)
    for i in range(5):
        for t in (0.15, 0.4, 0.65):
            p = pos(i, t)
            L.mancha((p[0], p[1], p[2] + 0.004), (0.03, 0.03, 0.008), 'roxo_escuro')


L.principal(__file__, construir)
