"""Donzelinha pousada de asas fechadas sobre o dorso: cabeça e tórax vermelhos, olhos vermelhos separados e abdome muito fino e comprido preto com anéis avermelhados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Idioneura ancilla'
NOME = 'Libélula'
NOME_EN = 'Ancilla threadtail'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.035


def construir():
    vm = 'invertebrados_vermelho_odonata'
    M.libelula(vm, 'preto', vm, comp=1.7, asas='fechadas', olhos_juntos=False, grosso=0.8,
               aneis=[(0.2, 'ferrugem'), (0.45, 'ferrugem'), (0.7, 'ferrugem')], cor_ponta='ferrugem')


L.principal(__file__, construir)
