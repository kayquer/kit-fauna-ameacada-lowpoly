"""Donzelinha pousada de asas fechadas sobre o dorso: finíssima, preta, olhos azuis separados e abdome muito comprido com a ponta azul."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Forcepsioneura lucia'
NOME = 'Libélula'
NOME_EN = 'Lucia threadtail'
CATEGORIA = 'DD'
TAMANHO_REAL = 0.04


def construir():
    az = 'invertebrados_azul_odonata'
    M.libelula('preto', 'preto', az, comp=2.0, asas='fechadas', olhos_juntos=False, grosso=0.65, cor_ponta=az)


L.principal(__file__, construir)
