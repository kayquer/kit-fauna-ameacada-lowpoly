"""Borboleta-tigre pequena de asas abertas: base laranja, faixa preta no meio, faixa amarela antes da ponta preta da asa anterior e asa posterior laranja com listra e borda pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Napeogenes rhezia rhezia'
NOME = 'Borboleta'
NOME_EN = 'Rhezia tigerwing'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.055


def construir():
    lar = 'invertebrados_laranja_asa'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.poli([(0.02, -0.1), (0.36, -0.34), (0.44, -0.04), (0.08, 0.04)], lar),
                         M.faixa((0.66, -0.56), (0.8, -0.14), 0.16, 'amarelo_ouro', 0.12)],
                des_post=[M.miolo(0.84, lar, (0.04, 0.0)),
                          M.faixa((0.12, 0.08), (0.5, 0.42), 0.07, 'preto')],
                cor_corpo='preto')


L.principal(__file__, construir)
