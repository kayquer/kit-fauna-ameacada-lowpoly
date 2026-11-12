"""Raia-sapo (focinho-de-vaca) nadando: raia-águia de cabeça saliente e arredondada à frente do disco, asas pontudas pardas com pintinhas claras, ventre branco e cauda em chicote longa com ferrão e pequena dorsal na base."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Myliobatis freminvillii'
NOME = 'Raia-sapo'
NOME_EN = 'Bullnose eagle ray'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.6


def construir():
    meio = M.meio_manta(0.7, 1.6, varrido=0.06, cabeca=0.07)
    d = M.disco(meio, 0.1, 'pardo', curva=-0.04, centro=(0, -0.05), anel=0.45)
    d.pintas(18, 0.014, 'pinta', t=(0.3, 0.85), semente=4)
    M.cabeca_aguia(-0.53, -0.28, 0.08, 0.075, 'pardo', z=0.0)
    L.olhos((0.075, -0.42, 0.045), 0.014)
    L.lamina([(0, 0), (0.04, 0.05), (0.07, 0.045), (0.08, 0.0)], 0.012, M.c('pardo'), pos=(0, 0.3, 0.02))
    M.cauda_chicote(0.32, 1.15, 0.022, 'pardo', ferrao='pinta')


L.principal(__file__, construir)
