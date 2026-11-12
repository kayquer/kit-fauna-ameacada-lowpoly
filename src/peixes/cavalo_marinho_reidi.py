"""Cavalo-marinho-do-focinho-longo em pé, nadando ereto: corpo amarelo com pintas brancas e pretas pequenas, focinho comprido e fino, coroa baixa e cauda enrolando para a frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hippocampus reidi'
NOME = 'Cavalo-marinho'
NOME_EN = 'Longsnout seahorse'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.175


def construir():
    info = M.cavalo_marinho('amarelo_ouro', 'laranja', focinho=0.34, iris='laranja', cor_ventre='amarelo_claro')
    M.cavalo_pintas(info, 22, 0.014, ['branco', 'branco', 'preto'], seed=5)


L.principal(__file__, construir)
