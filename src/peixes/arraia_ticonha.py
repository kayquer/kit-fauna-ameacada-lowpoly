"""Arraia-ticonha nadando: raia de cabeça alta e quadrada com a frente dividida em dois lobos (focinho de vaca), asas pontudas pardas, ventre branco e cauda em chicote com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Rhinoptera brasiliensis'
NOME = 'Arraia-ticonha'
NOME_EN = 'Brazilian cownose ray'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.6


def construir():
    meio = M.meio_manta(0.7, 1.5, varrido=0.05, cabeca=0.1)
    M.disco(meio, 0.1, 'pardo', curva=-0.04, centro=(0, -0.05), anel=0.45)
    # cabeça quadrada e alta com dois lobos na frente
    L.prisma([(0, -0.43), (0.035, -0.47), (0.08, -0.47), (0.1, -0.43), (0.1, -0.3), (-0.1, -0.3), (-0.1, -0.43),
              (-0.08, -0.47), (-0.035, -0.47)], 0.08, (0, 0, 0.02), M.c('pardo'), eixo='Z')
    L.tubo([(0, -0.4, 0.03), (0, -0.2, 0.04), (0, 0.15, 0.03), (0, 0.33, 0.0)],
           [(0.1, 0.05), (0.12, 0.06), (0.1, 0.05), (0.03, 0.02)], M.c('pardo'), lados=6)
    L.olhos((0.1, -0.38, 0.04), 0.014)
    L.lamina([(0, 0), (0.04, 0.05), (0.07, 0.045), (0.08, 0.0)], 0.012, M.c('pardo'), pos=(0, 0.3, 0.02))
    M.cauda_chicote(0.32, 0.9, 0.022, 'pardo', ferrao='pinta')


L.principal(__file__, construir)
