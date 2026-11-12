"""Raia-sapo (de Goode) nadando: raia-águia de cabeça saliente e estreita, asas de pontas mais arredondadas, dorso oliva-pardo liso sem pintas, ventre branco e cauda em chicote muito longa com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Myliobatis goodei'
NOME = 'Raia-sapo'
NOME_EN = 'Southern eagle ray'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.0


def construir():
    meio = M.meio_manta(0.75, 1.5, varrido=0.0, cabeca=0.06)
    meio[5] = (meio[5][0] * 0.97, meio[5][1] - 0.04)   # ponta da asa menos varrida
    M.disco(meio, 0.1, 'oliva', curva=-0.03, centro=(0, -0.05), anel=0.45)
    M.cabeca_aguia(-0.56, -0.3, 0.065, 0.07, 'oliva', z=0.0)
    L.olhos((0.062, -0.45, 0.04), 0.013)
    L.lamina([(0, 0), (0.04, 0.05), (0.07, 0.045), (0.08, 0.0)], 0.012, M.c('oliva'), pos=(0, 0.32, 0.02))
    M.cauda_chicote(0.34, 1.45, 0.022, 'oliva', ferrao='pinta')


L.principal(__file__, construir)
