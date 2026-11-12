"""Cavalo-marinho-patagônico em pé, nadando ereto: corpo pardo-alaranjado salpicado de pintinhas escuras, focinho curto, coroa alta e cauda enrolando para a frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hippocampus patagonicus'
NOME = 'Cavalo-marinho'
NOME_EN = 'Patagonian seahorse'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.15


def construir():
    info = M.cavalo_marinho('ruivo', 'marrom_medio', focinho=0.2, iris='vermelho', cor_ventre='caramelo')
    # coroa mais alta
    L.cone(0.035, 0.14, (0, 0.05, 1.72), 'marrom_medio', lados=4, rot=(-15, 0, 0))
    M.cavalo_pintas(info, 24, 0.012, ['marrom_escuro', 'marrom_escuro', 'bege'], seed=8)


L.principal(__file__, construir)
