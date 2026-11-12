"""Calango (Kentropyx vanzoi) rente ao chão: lagarto esguio de cauda muito longa, flancos verdes com listras longitudinais amarelo-claras e dorso marrom-escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Kentropyx vanzoi'
NOME = 'Calango'
NOME_EN = "Vanzolini's kentropyx"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    c = M.lagarto('repteis_verde_lagarto', cor_cabeca='repteis_bronze', cor_cauda='repteis_bronze', larg=0.1, alt=0.08,
                  cab_comp=0.27, cab_larg=0.09, focinho=0.35, cauda=2.2, curva=0.4, perna=1.1)
    t = c['tronco']
    M.listra(t, 0.0, 1.0, 90, 0.035, 'marrom_escuro', n=5)
    for ang in (58, 122, 25, 155):
        M.listra(t, 0.0, 1.0, ang, 0.009, 'amarelo_claro', n=5)
    for ang in (40, 140):
        M.listra(t, 0.0, 1.0, ang, 0.009, 'marrom_escuro', n=5)


L.principal(__file__, construir)
