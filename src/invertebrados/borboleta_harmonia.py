"""Borboleta-tigre de asas abertas: asas longas laranja com listras pretas, ponta da asa anterior preta com pintas creme e asa posterior laranja de borda preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Tithorea harmonia caissara'
NOME = 'Borboleta'
NOME_EN = 'Harmonia tiger-wing'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.07


def construir():
    lar, cre = 'invertebrados_laranja_asa', 'invertebrados_creme_asa'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.poli([(0.05, -0.1), (0.4, -0.36), (0.5, -0.08)], lar),
                         M.poli([(0.48, -0.38), (0.72, -0.48), (0.66, -0.06), (0.56, -0.04)], lar),
                         M.ponto((0.92, -0.56), 0.05, cre), M.ponto((1.06, -0.52), 0.045, cre),
                         M.ponto((0.85, -0.38), 0.045, cre), M.ponto((1.0, -0.4), 0.04, cre)],
                des_post=[M.miolo(0.8, lar, (0.05, 0.0)),
                          M.faixa((0.1, 0.15), (0.6, 0.12), 0.06, 'preto'),
                          M.ponto((0.6, 0.42), 0.035, 'branco', 4), M.ponto((0.42, 0.5), 0.035, 'branco', 4)],
                cor_corpo='preto')


L.principal(__file__, construir)
