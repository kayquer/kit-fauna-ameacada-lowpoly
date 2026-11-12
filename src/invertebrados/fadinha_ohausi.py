"""Fadinha (licenídeo) de asas abertas: cinza-pardacenta, com manchas laranja na asa posterior, pinta preta e caudinhas finas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Strymon ohausi'
NOME = 'Fadinha'
NOME_EN = 'Ohausi hairstreak'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    lar = 'invertebrados_laranja_asa'
    M.borboleta('pequena', 'cinza', 'cinza',
                des_ant=[M.faixa((0.55, -0.6), (0.62, -0.05), 0.08, lar, 0.12)],
                des_post=[M.faixa((0.72, 0.2), (0.3, 0.6), 0.14, lar, 0.12),
                          M.ponto((0.44, 0.56), 0.04, 'preto', 4), M.ponto((0.6, 0.44), 0.035, 'preto', 4)],
                caudas=[((0.34, 0.6), (0.38, 0.86), 0.025, 'preto'), ((0.48, 0.58), (0.54, 0.76), 0.025, 'preto')],
                cor_corpo='grafite', pernas=6, cor_antena='preto')


L.principal(__file__, construir)
