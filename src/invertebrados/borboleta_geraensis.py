"""Borboleta-coruja de asas abertas: marrom-escura, com faixa creme-amarelada larga e oblíqua na asa anterior e ocelos de anel ferrugem na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Dasyophthalma geraensis'
NOME = 'Borboleta'
NOME_EN = 'Geraes owl butterfly'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.09


def construir():
    M.borboleta('caraxine', 'marrom_escuro', 'marrom_escuro',
                des_ant=[M.faixa((0.3, -0.5), (0.96, -0.12), 0.18, 'palha', 0.12),
                         M.ponto((0.92, -0.68), 0.035, 'branco', 4)],
                des_post=[M.faixa((0.1, 0.02), (0.84, 0.3), 0.1, 'palha', 0.04),
                          M.ocelo((0.7, 0.46), 0.07, ('ferrugem', 'preto', 'branco')),
                          M.ocelo((0.52, 0.66), 0.07, ('ferrugem', 'preto', 'branco'))],
                cor_corpo='marrom_escuro', corpo=1.3)


L.principal(__file__, construir)
