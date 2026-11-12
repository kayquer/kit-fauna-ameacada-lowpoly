"""Lagartixa-pintada rente ao chão: lagarto esguio de focinho pontudo, dorso quase preto com fileiras de pintas brancas, listras claras finas e cauda longa cinza-esverdeada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Contomastix vacariensis'
NOME = 'Lagartixa-pintada'
NOME_EN = 'Vacaria whiptail'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('grafite', cor_cabeca='repteis_calango', cor_cauda='repteis_oliva_cobra', larg=0.1, alt=0.075, cab_comp=0.27, cab_larg=0.09,
                  focinho=0.35, cauda=1.9, curva=-0.35)
    t = c['tronco']
    M.pintas(t, 7, 'branco', 0.012, angs=(15, 40, 140, 165), semente=0)
    M.pintas(t, 7, 'branco', 0.012, angs=(15, 40, 140, 165), semente=1)
    for ang in (65, 115):
        M.listra(t, 0.0, 1.0, ang, 0.008, 'cinza_claro', n=5)


L.principal(__file__, construir)
