"""Prepona de asas abertas: preta, com faixa azul-esverdeada iridescente que atravessa as asas anterior e posterior, ponta da asa anterior em gancho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Prepona deiphile deiphile'
NOME = 'Borboleta'
NOME_EN = 'Deiphile prepona'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.09


def construir():
    az = 'invertebrados_azul_iris'
    M.borboleta('caraxine', 'preto', 'preto',
                des_ant=[M.faixa((0.3, -0.02), (0.8, -0.64), 0.24, az, 0.14)],
                des_post=[M.faixa((0.04, 0.0), (0.82, 0.22), 0.3, az, 0.18)],
                cor_corpo='preto', corpo=1.3)


L.principal(__file__, construir)
