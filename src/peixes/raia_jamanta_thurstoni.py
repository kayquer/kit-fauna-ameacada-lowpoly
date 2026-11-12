"""Raia-jamanta (manta-vampira) planando: asas com a borda da frente em dupla curva (côncava junto à cabeça, convexa depois), dorso azul-escuro, ventre branco, lobos cefálicos e cauda média."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mobula thurstoni'
NOME = 'Raia-jamanta'
NOME_EN = 'Bentfin devil ray'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.8


def construir():
    meio = M.meio_manta(0.85, 2.1, varrido=0.1, onda=0.09, cabeca=0.11)
    M.disco(meio, 0.1, 'baleia', curva=-0.05, centro=(0, -0.05), anel=0.45)
    L.tubo([(0, -0.44, 0.0), (0, -0.28, 0.03), (0, 0.1, 0.04), (0, 0.4, 0.0)],
           [(0.11, 0.04), (0.15, 0.07), (0.13, 0.07), (0.04, 0.03)], M.c('baleia'), lados=6)
    M.lobos_cefalicos(0.105, -0.43, -0.01, 0.12, 'baleia', r=0.03)
    L.olhos((0.14, -0.38, 0.02), 0.016)
    L.lamina([(0, 0), (0.06, 0.08), (0.1, 0.07), (0.12, 0.0)], 0.015, M.c('baleia'), pos=(0, 0.33, 0.03))
    M.cauda_chicote(0.4, 0.65, 0.022, 'baleia')


L.principal(__file__, construir)
