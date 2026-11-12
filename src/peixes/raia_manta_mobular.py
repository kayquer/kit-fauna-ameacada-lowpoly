"""Raia-manta (jamanta-do-mediterrâneo) planando: asas largas e pontudas, dorso preto-azulado liso, ventre branco, lobos cefálicos, nadadeira dorsal com a ponta branca e cauda longa com ferrão na base."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mobula mobular'
NOME = 'Raia-manta'
NOME_EN = 'Spinetail devil ray'
CATEGORIA = 'VU'
TAMANHO_REAL = 5.2


def construir():
    meio = M.meio_manta(0.85, 2.1, varrido=0.1, cabeca=0.1)
    M.disco(meio, 0.1, 'manta', curva=-0.05, centro=(0, -0.05), anel=0.45)
    L.tubo([(0, -0.44, 0.0), (0, -0.28, 0.03), (0, 0.1, 0.04), (0, 0.4, 0.0)],
           [(0.11, 0.04), (0.15, 0.07), (0.13, 0.07), (0.04, 0.03)], M.c('manta'), lados=6)
    M.lobos_cefalicos(0.095, -0.43, -0.01, 0.13, 'manta', r=0.03)
    L.olhos((0.13, -0.38, 0.02), 0.016)
    # dorsal com a ponta branca
    dorsal = [(0, 0), (0.07, 0.09), (0.11, 0.08), (0.13, 0.0)]
    L.lamina(dorsal, 0.015, M.c('manta'), pos=(0, 0.33, 0.03))
    L.lamina([(0.045, 0.058), (0.07, 0.09), (0.11, 0.08), (0.105, 0.055)], 0.024, M.c('branco'),
             pos=(0, 0.33, 0.03))
    M.cauda_chicote(0.4, 0.95, 0.022, 'manta', ferrao='cinza_claro')


L.principal(__file__, construir)
