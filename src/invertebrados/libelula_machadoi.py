"""Donzelinha pousada de asas fechadas sobre o dorso: tórax pardo-alaranjado, asas cor de âmbar e abdome longo vermelho vivo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Inpabasis machadoi'
NOME = 'Libélula'
NOME_EN = "Machado's damselfly"
CATEGORIA = 'LC'
TAMANHO_REAL = 0.04


def construir():
    M.libelula('caramelo', 'invertebrados_vermelho_odonata', 'marrom_escuro', comp=1.6, asas='fechadas',
               olhos_juntos=False, grosso=0.9, cor_asa='invertebrados_vidro_ambar', cor_pernas='caramelo')


L.principal(__file__, construir)
