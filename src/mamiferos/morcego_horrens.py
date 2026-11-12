"""Morcego (Furipterus horrens) de asas abertas: morcego minúsculo cinza-fumaça, sem folha nasal, com orelhas em funil que cobrem os olhos, polegar quase sumido e cauda dentro de uma membrana longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Furipterus horrens'
NOME = 'Morcego'
NOME_EN = 'Thumbless bat'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    M.morcego('cinza', 'grafite', corpo=0.2, r_corpo=0.04, cab_r=0.04, focinho=0.18, orelha=(0.05, 0.04),
              orelha_funil=True, orelha_cor='cinza_claro', cauda=0.2, ventre='cinza_claro', osso='grafite')


L.principal(__file__, construir)
