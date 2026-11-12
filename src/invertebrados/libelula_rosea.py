"""Donzelinha pousada de asas fechadas sobre o dorso: tórax cinza-esverdeado, olhos escuros separados e abdome longo rosa-avermelhado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Inpabasis rosea'
NOME = 'Libélula'
NOME_EN = 'Rosy damselfly'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.04


def construir():
    M.libelula('verde_oliva', 'invertebrados_rosa_odonata', 'marrom_escuro', comp=1.6, asas='fechadas',
               olhos_juntos=False, grosso=0.9, cor_pernas='verde_oliva')


L.principal(__file__, construir)
