"""Lesma veronicelídea rastejando: corpo achatado e oval inteiramente coberto pelo manto marrom-avermelhado, com linha clara no meio do dorso, pintas escuras e dois tentáculos curtos."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Phyllocaulis renschi'
NOME = 'Lesma'
NOME_EN = 'Leatherleaf slug'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    cor = 'invertebrados_lesma'
    # sola clara por baixo e manto (noto) achatado por cima
    L.tubo([(0, -0.52, 0.03), (0, -0.4, 0.03), (0, 0.4, 0.03), (0, 0.52, 0.03)],
           [(0.12, 0.03), (0.2, 0.03), (0.2, 0.03), (0.1, 0.03)], 'bege', lados=6)
    L.tubo([(0, -0.56, 0.05), (0, -0.46, 0.08), (0, -0.2, 0.11), (0, 0.2, 0.11), (0, 0.46, 0.08), (0, 0.56, 0.05)],
           [(0.12, 0.04), (0.22, 0.09), (0.25, 0.12), (0.25, 0.12), (0.21, 0.09), (0.1, 0.04)], cor, lados=8)
    # linha clara do dorso
    L.tubo([(0, -0.42, 0.155), (0, -0.2, 0.222), (0, 0.2, 0.222), (0, 0.42, 0.155)], [0.014, 0.016, 0.016, 0.014], 'bege', lados=4)
    # tentáculos
    L.par(L.cano, (0.04, -0.53, 0.05), (0.08, -0.68, 0.15), 0.014, 'marrom_medio', lados=4)
    L.par(L.mancha, (0.08, -0.68, 0.15), (0.02, 0.02, 0.02), 'marrom_escuro')
    rnd = random.Random(6)
    for _ in range(18):
        pos, rot = L.na_superficie((0, 0.11), (0.235, 0.112), rnd.choice((rnd.uniform(40, 78), rnd.uniform(102, 140))),
                                   rnd.uniform(-0.34, 0.34))
        L.mancha(pos, (0.025, 0.035, 0.012), 'marrom_escuro', rot=rot)


L.principal(__file__, construir)
