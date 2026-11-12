"""Diabinha (hesperiídeo) de asas abertas: corpo grosso e antenas em gancho, asas pretas com listras brancas paralelas, como uma zebra."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Zonia zonia diabo'
NOME = 'Diabinha'
NOME_EN = 'Zonia skipper'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.045


def construir():
    br = 'branco'
    M.borboleta('saltadora', 'preto', 'preto',
                des_ant=[M.faixa((0.1, -0.2), (0.36, 0.06), 0.06, br), M.faixa((0.3, -0.42), (0.6, 0.0), 0.06, br),
                         M.faixa((0.52, -0.56), (0.8, -0.1), 0.06, br),
                         M.faixa((0.74, -0.68), (0.96, -0.36), 0.05, br)],
                des_post=[M.faixa((0.04, 0.12), (0.58, 0.04), 0.06, br), M.faixa((0.06, 0.28), (0.6, 0.22), 0.06, br),
                          M.faixa((0.1, 0.42), (0.5, 0.42), 0.05, br)],
                cor_corpo='preto', antena='gancho', corpo=1.5, pernas=6, abdomen=0.55)


L.principal(__file__, construir)
