"""Rato-da-árvore (Rhipidomys cariri) em pé: rato arborícola alaranjado-amarronzado de ventre branco, olhos grandes, orelhas grandes, patas traseiras largas e cauda longa terminando em pincel escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Rhipidomys cariri'
NOME = 'Rato-da-árvore'
NOME_EN = 'Cariri climbing mouse'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    M.roedor('caramelo', comp=0.45, alt=0.12, rx=0.085, rz=0.08, ventre='branco', perna_r=0.02, cab_comp=0.18,
             cab_r=0.072, focinho=0.4, nariz='pele_rosa', orelha=(0.06, 0.04), orelha_cor='marrom_medio',
             r_olho=0.017, cauda_comp=0.6, cauda_r=0.014, cauda_cor='marrom_medio', cauda_ponta='marrom_escuro',
             pe=(0.045, 0.075, 0.015), cor_pe='bege')


L.principal(__file__, construir)
