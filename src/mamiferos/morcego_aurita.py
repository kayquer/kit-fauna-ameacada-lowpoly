"""Morcego (Lonchorhina aurita) de asas abertas: morcego castanho-avermelhado com folha nasal longuíssima em forma de espada, orelhas enormes e pontudas e cauda longa dentro da membrana."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Lonchorhina aurita'
NOME = 'Morcego'
NOME_EN = "Tomes's sword-nosed bat"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.35


def construir():
    M.morcego('mamiferos_gerais_morcego', 'mamiferos_gerais_membrana', corpo=0.2, r_corpo=0.04, cab_r=0.036,
              focinho=0.3, orelha=(0.1, 0.035), folha=0.085, cor_folha='pele_rosa', cauda=0.22, ventre='castanho')


L.principal(__file__, construir)
