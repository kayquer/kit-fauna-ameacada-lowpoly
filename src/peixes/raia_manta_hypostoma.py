"""Raia-manta (manta-pequena) planando: jamanta pequena de asas curtas e menos varridas, dorso preto, ventre branco, lobos cefálicos curtos e cauda fina mais longa que o disco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mobula hypostoma'
NOME = 'Raia-manta'
NOME_EN = 'Atlantic devil ray'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    meio = M.meio_manta(0.95, 1.85, varrido=0.04, cabeca=0.13)
    M.disco(meio, 0.12, 'manta', curva=-0.03, centro=(0, -0.05), anel=0.5)
    L.tubo([(0, -0.48, 0.0), (0, -0.3, 0.04), (0, 0.1, 0.05), (0, 0.45, 0.0)],
           [(0.12, 0.04), (0.16, 0.08), (0.14, 0.08), (0.04, 0.03)], M.c('manta'), lados=6)
    M.lobos_cefalicos(0.11, -0.47, -0.01, 0.09, 'manta', r=0.028)
    L.olhos((0.15, -0.42, 0.02), 0.016)
    L.lamina([(0, 0), (0.05, 0.06), (0.08, 0.05), (0.1, 0.0)], 0.015, M.c('manta'), pos=(0, 0.38, 0.03))
    M.cauda_chicote(0.45, 1.15, 0.02, 'manta')


L.principal(__file__, construir)
