"""Asa-de-vidro de asas abertas: asas transparentes com nervuras e borda pretas e faixa de pintas brancas antes da ponta da asa anterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Episcada vitrea'
NOME = 'Asa-de-vidro'
NOME_EN = 'Glasswing'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.045


def construir():
    vd = 'invertebrados_vidro'
    M.borboleta('longa', 'preto', 'preto',
                des_ant=[M.miolo(0.86, vd, (0.04, 0.0)), M.veias('preto', 0.022),
                         M.faixa((0.82, -0.62), (0.95, -0.34), 0.08, 'branco', 0.06)],
                des_post=[M.miolo(0.86, vd, (0.04, 0.0)), M.veias('preto', 0.022)],
                cor_corpo='preto')


L.principal(__file__, construir)
