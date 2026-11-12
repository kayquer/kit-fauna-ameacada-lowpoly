"""Estrela-do-mar deitada: sete braços finos de tamanhos desiguais (ela se divide e regenera), castanho-alaranjada com espinhos azuis espalhados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Coscinasterias tenuispina'
NOME = 'Estrela-do-mar'
NOME_EN = 'Blue spiny sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.15


def construir():
    comps = [1.0, 0.95, 0.55, 0.5, 1.0, 0.98, 0.92]
    pos = M.estrela(7, 1.0, 'castanho', larg=0.11, alt=0.07, disco=0.17, comps=comps, lados=5)
    for i in range(7):
        for k, t in enumerate((0.15, 0.32, 0.5, 0.68, 0.85)):
            if comps[i] < 0.7 and t > 0.6:
                continue
            L.mancha(pos(i, t, (-0.5, 0.5)[k % 2]), (0.025, 0.025, 0.025), 'invertebrados_azul_odonata')


L.principal(__file__, construir)
