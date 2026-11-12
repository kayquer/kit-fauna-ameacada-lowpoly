"""Fadinha de asas abertas: azul-metálico com borda preta larga, pintas brancas na margem, pinta vermelha perto da cauda curta da asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Rhetus belphegor'
NOME = 'Fadinha'
NOME_EN = 'Belphegor metalmark'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.04


def construir():
    az = 'invertebrados_azul_metal'
    M.borboleta('pequena', 'preto', 'preto',
                des_ant=[M.miolo(0.7, az, (0.04, 0.0)),
                         M.ponto((0.88, -0.6), 0.035, 'branco', 4), M.ponto((0.9, -0.4), 0.035, 'branco', 4)],
                des_post=[M.miolo(0.72, az, (0.04, 0.0)),
                          M.ponto((0.66, 0.42), 0.035, 'branco', 4), M.ponto((0.44, 0.6), 0.035, 'branco', 4),
                          M.ponto((0.28, 0.56), 0.045, 'invertebrados_vermelho_asa', 4)],
                caudas=[((0.4, 0.6), (0.44, 0.84), 0.06, 'preto')])


L.principal(__file__, construir)
