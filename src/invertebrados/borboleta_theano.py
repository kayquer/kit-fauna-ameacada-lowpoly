"""Borboleta-pierídea de asas abertas: preta, com riscos amarelos compridos entre as nervuras das quatro asas e fileira de pintas amarelas antes da ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Charonias theano'
NOME = 'Borboleta'
NOME_EN = 'Theano white'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.06


def construir():
    am = 'amarelo_claro'
    M.borboleta('ninfalida', 'preto', 'preto',
                des_ant=[M.faixa((0.12, -0.18), (0.66, -0.5), 0.09, am, 0.06),
                         M.faixa((0.16, -0.04), (0.72, -0.24), 0.09, am, 0.06),
                         M.ponto((0.86, -0.62), 0.04, am, 4), M.ponto((0.92, -0.48), 0.04, am, 4),
                         M.ponto((0.9, -0.34), 0.04, am, 4)],
                des_post=[M.faixa((0.12, 0.0), (0.68, 0.1), 0.1, am, 0.07),
                          M.faixa((0.12, 0.12), (0.62, 0.4), 0.1, am, 0.07),
                          M.faixa((0.1, 0.24), (0.4, 0.62), 0.1, am, 0.07)],
                cor_corpo='preto', pernas=6)


L.principal(__file__, construir)
