"""Borboleta-palha de asas abertas: asas alongadas amarelo-ocre translúcidas, com nervuras e bordas pretas e mancha preta no meio da asa anterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Actinote quadra'
NOME = 'Borboleta-palha'
NOME_EN = 'Quadra actinote'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.06


def construir():
    oc = 'invertebrados_ocre'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.miolo(0.84, oc, (0.04, 0.0)), M.veias('preto', 0.02),
                         M.faixa((0.42, -0.4), (0.55, -0.1), 0.08, 'preto')],
                des_post=[M.miolo(0.82, oc, (0.04, 0.0)), M.veias('preto', 0.02)],
                cor_corpo='preto', cor_abdomen='invertebrados_ocre')


L.principal(__file__, construir)
