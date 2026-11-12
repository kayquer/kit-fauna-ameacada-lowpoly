"""Raia-sapo (falcão-do-atlântico) nadando: raia-águia pequena de cabeça larga e saliente, asas pontudas cinza-pardacentas, ventre branco e cauda em chicote de comprimento médio com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Myliobatis ridens'
NOME = 'Raia-sapo'
NOME_EN = 'Shortnose eagle ray'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.2


def construir():
    meio = M.meio_manta(0.72, 1.65, varrido=0.08, cabeca=0.08)
    M.disco(meio, 0.1, 'cinza_pardo', curva=-0.04, centro=(0, -0.05), anel=0.45)
    M.cabeca_aguia(-0.5, -0.28, 0.095, 0.075, 'cinza_pardo', z=0.0)
    L.olhos((0.09, -0.4, 0.045), 0.014)
    L.lamina([(0, 0), (0.04, 0.05), (0.07, 0.045), (0.08, 0.0)], 0.012, M.c('cinza_pardo'), pos=(0, 0.3, 0.02))
    M.cauda_chicote(0.32, 0.8, 0.022, 'cinza_pardo', ferrao='pinta')


L.principal(__file__, construir)
