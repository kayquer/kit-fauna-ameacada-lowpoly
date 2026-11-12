"""Estrela-gigante-caribenha deitada: estrela grossa e alta de cinco braços curtos, laranja-avermelhada, com rede de tubérculos amarelados no dorso."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Oreaster reticulatus'
NOME = 'Estrela-gigante-caribenha'
NOME_EN = 'Red cushion sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    pos = M.estrela(5, 1.0, 'invertebrados_laranja_estrela', larg=0.36, alt=0.17, disco=0.42, lados=6)
    tb = 'invertebrados_tuberculo'
    for i in range(5):
        for t in (0.1, 0.32, 0.54, 0.76):
            L.mancha(pos(i, t), (0.045, 0.045, 0.035), tb)
        for t in (0.2, 0.44):
            for lado in (-0.65, 0.65):
                L.mancha(pos(i, t, lado), (0.035, 0.035, 0.03), tb)
    L.mancha((0, 0, 0.33), (0.06, 0.06, 0.04), tb)


L.principal(__file__, construir)
