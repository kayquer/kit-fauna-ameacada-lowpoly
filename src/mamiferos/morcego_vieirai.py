"""Morcego (Xeronycteris vieirai) de asas abertas: morcego-beija-flor da Caatinga, pardo-claro, de focinho muito comprido e fino com folha nasal pequena, orelhas curtas e sem cauda aparente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Xeronycteris vieirai'
NOME = 'Morcego'
NOME_EN = "Vieira's long-tongued bat"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    M.morcego('castanho', 'mamiferos_gerais_membrana', corpo=0.2, r_corpo=0.04, cab_r=0.034, focinho=0.6,
              orelha=(0.04, 0.025), folha=0.025, ventre='bege', uropatagio=True)


L.principal(__file__, construir)
