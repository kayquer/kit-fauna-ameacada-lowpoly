"""Fadinha (licenídeo) de asas abertas: lilás-acinzentada, com listras pretas e creme oblíquas, faixa laranja na asa posterior e duas caudinhas finas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Arawacus aethesa'
NOME = 'Fadinha'
NOME_EN = 'Aethesa hairstreak'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.035


def construir():
    li, cr = 'invertebrados_lilas_cinza', 'invertebrados_creme_asa'
    M.borboleta('pequena', li, li,
                des_ant=[M.faixa((0.2, -0.36), (0.5, 0.06), 0.05, 'preto'),
                         M.faixa((0.42, -0.5), (0.7, -0.04), 0.05, 'preto'),
                         M.faixa((0.64, -0.62), (0.88, -0.18), 0.05, 'preto'),
                         M.faixa((0.31, -0.43), (0.6, 0.01), 0.03, cr)],
                des_post=[M.faixa((0.1, -0.04), (0.2, 0.6), 0.05, 'preto'),
                          M.faixa((0.4, -0.06), (0.4, 0.62), 0.05, 'preto'),
                          M.faixa((0.62, 0.06), (0.56, 0.5), 0.07, 'invertebrados_laranja_asa'),
                          M.faixa((0.28, -0.05), (0.3, 0.62), 0.03, cr)],
                caudas=[((0.4, 0.62), (0.44, 0.9), 0.025, 'preto'), ((0.54, 0.56), (0.6, 0.76), 0.025, 'preto')],
                cor_corpo='grafite', pernas=6, cor_antena='preto')


L.principal(__file__, construir)
