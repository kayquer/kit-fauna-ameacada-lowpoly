"""Raia-jamanta (manta-chilena) planando: asas muito largas e falcadas, dorso cinza-oliva com ventre branco, lobos cefálicos e cauda curta sem ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mobula tarapacana'
NOME = 'Raia-jamanta'
NOME_EN = 'Chilean devil ray'
CATEGORIA = 'VU'
TAMANHO_REAL = 3.7


def construir():
    meio = M.meio_manta(0.8, 2.2, varrido=0.15, cabeca=0.1)
    M.disco(meio, 0.1, 'oliva', curva=-0.06, centro=(0, -0.05), anel=0.45)
    L.tubo([(0, -0.42, 0.0), (0, -0.26, 0.03), (0, 0.1, 0.04), (0, 0.38, 0.0)],
           [(0.12, 0.04), (0.16, 0.07), (0.14, 0.07), (0.04, 0.03)], M.c('oliva'), lados=6)
    M.lobos_cefalicos(0.1, -0.41, -0.01, 0.14, 'oliva', r=0.032)
    L.olhos((0.14, -0.35, 0.02), 0.016)
    L.lamina([(0, 0), (0.06, 0.07), (0.1, 0.06), (0.12, 0.0)], 0.015, M.c('oliva'), pos=(0, 0.32, 0.03))
    M.cauda_chicote(0.38, 0.38, 0.022, 'oliva')


L.principal(__file__, construir)
