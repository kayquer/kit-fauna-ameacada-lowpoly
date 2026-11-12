"""Donzelinha pousada de asas fechadas sobre o dorso: preto-azulada metálica, olhos azuis separados, abdome fino e comprido com a ponta azul-clara."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Aceratobasis cornicauda'
NOME = 'Libélula'
NOME_EN = 'Cornicauda damselfly'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.045


def construir():
    az = 'invertebrados_azul_odonata'
    M.libelula('invertebrados_preto_azulado', 'invertebrados_preto_azulado', az, comp=1.75, asas='fechadas',
               olhos_juntos=False, grosso=0.85, cor_ponta=az, aneis=[(0.1, az)])


L.principal(__file__, construir)
