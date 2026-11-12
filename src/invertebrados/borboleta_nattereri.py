"""Borboleta-helicônio de asas abertas: asas longas e estreitas pretas, base laranja e faixa amarela na asa anterior, asa posterior laranja com listra e borda pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Heliconius nattereri'
NOME = 'Borboleta'
NOME_EN = "Natterer's longwing"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.08


def construir():
    lar = 'invertebrados_laranja_asa'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.poli([(0.03, -0.1), (0.42, -0.38), (0.54, -0.04), (0.08, 0.04)], lar),
                         M.faixa((0.66, -0.6), (0.78, -0.2), 0.12, 'amarelo_claro', 0.09),
                         M.ponto((1.08, -0.52), 0.03, 'branco', 4), M.ponto((1.0, -0.42), 0.03, 'branco', 4)],
                des_post=[M.miolo(0.78, lar, (0.04, 0.0)),
                          M.faixa((0.14, 0.12), (0.62, 0.1), 0.07, 'preto')],
                cor_corpo='preto')


L.principal(__file__, construir)
