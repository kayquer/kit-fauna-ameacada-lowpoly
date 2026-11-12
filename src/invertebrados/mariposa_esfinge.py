"""Mariposa-esfinge de asas abertas: corpo em fuso grosso, asas anteriores estreitas e compridas marrons com linhas escuras e asas posteriores pequenas ocre."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Aleuron prominens'
NOME = 'Mariposa-esfinge'
NOME_EN = 'Prominent sphinx'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.07


def construir():
    mr = 'invertebrados_marrom_asa'
    M.borboleta('esfinge', 'castanho', mr,
                des_ant=[M.faixa((0.2, -0.18), (0.5, 0.06), 0.04, mr), M.faixa((0.62, -0.38), (0.78, 0.0), 0.04, mr),
                         M.faixa((0.3, -0.12), (1.1, -0.36), 0.025, 'marrom_escuro')],
                des_post=[M.miolo(0.78, 'invertebrados_ocre', (0.03, 0.0))],
                cor_corpo='castanho', cor_abdomen='castanho', antena='gancho', cor_antena='marrom_escuro',
                corpo=1.9, pernas=6, abdomen=0.7, ang=8)


L.principal(__file__, construir)
