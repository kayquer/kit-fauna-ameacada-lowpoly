"""Lagartinho-de-linhares rente ao chão: lagarto esguio de focinho pontudo e cauda muito longa, dorso pardo com listras creme de cada lado, faixa lateral escura e flancos esverdeados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Ameivula nativo'
NOME = 'Lagartinho-de-linhares'
NOME_EN = 'Linhares whiptail'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_bronze', cor_cauda='repteis_calango', larg=0.1, alt=0.075, cab_comp=0.27, cab_larg=0.09, focinho=0.35,
                  cauda=2.1, curva=0.35, perna=1.05)
    t = c['tronco']
    for ang in (62, 118):
        M.listra(t, 0.0, 1.0, ang, 0.011, 'creme', n=5)
    for ang in (30, 150):
        M.listra(t, 0.0, 1.0, ang, 0.014, 'marrom_escuro', n=5)
    for ang in (8, 172):
        M.listra(t, 0.08, 0.95, ang, 0.014, 'verde_oliva', n=5)
    for ang in (62, 118):
        M.listra(c['cauda'], 0.0, 0.35, ang, 0.009, 'creme', n=4)


L.principal(__file__, construir)
