"""Estrela-do-mar deitada em forma de cometa: disco minúsculo e cinco braços longos e cilíndricos, um bem maior que os outros, pardo-acinzentada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Linckia guildingi'
NOME = 'Estrela-do-mar'
NOME_EN = 'Common comet star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    pos = M.estrela(5, 1.0, 'pardo', larg=0.075, alt=0.075, disco=0.12, comps=[1.0, 0.62, 0.7, 0.66, 0.6],
                    lados=6, giro=10)
    for i in range(5):
        for t in (0.3, 0.6):
            L.mancha(pos(i, t), (0.02, 0.02, 0.015), 'marrom_medio')


L.principal(__file__, construir)
