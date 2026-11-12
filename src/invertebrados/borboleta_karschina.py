"""Borboleta-itomíinea de asas abertas: asas amarelo-claras translúcidas, com faixa preta oblíqua e ponta preta na asa anterior e borda preta na posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Scada karschina delicata'
NOME = 'Borboleta'
NOME_EN = 'Karschina clearwing'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.05


def construir():
    am = 'amarelo_claro'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.poli([(0.04, -0.08), (0.4, -0.34), (0.5, -0.04), (0.08, 0.03)], am),
                         M.poli([(0.58, -0.46), (0.82, -0.56), (0.84, -0.26), (0.66, -0.14)], am)],
                des_post=[M.miolo(0.8, am, (0.04, 0.0))],
                cor_corpo='preto')


L.principal(__file__, construir)
