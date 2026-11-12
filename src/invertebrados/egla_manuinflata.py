"""Egla andando: crustáceo de água doce pardo-acinzentado, carapaça alongada com rostro pontudo e mãos dos quelípodos muito infladas e arredondadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Aegla manuinflata'
NOME = 'Egla'
NOME_EN = 'Inflated-hand aeglid crab'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.055


def construir():
    M.egla('pardo', 'marrom_escuro', palma=2.0, garra_comp=0.9, cor_garra='marrom_medio')


L.principal(__file__, construir)
