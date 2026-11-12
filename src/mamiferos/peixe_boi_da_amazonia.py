"""Peixe-boi-da-amazônia nadando: corpo cinza-escuro liso, menor e mais esguio que o marinho, grande mancha branco-rosada no peito e na barriga, peitorais sem unhas e cauda arredondada em remo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Trichechus inunguis'
NOME = 'Peixe-boi-da-amazônia'
NOME_EN = 'Amazonian manatee'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.8


def construir():
    cor = 'grafite'
    perfil = [(-0.82, 0.27, 0.05, 0.05), (-0.75, 0.29, 0.09, 0.09), (-0.6, 0.31, 0.13, 0.12), (-0.45, 0.33, 0.16, 0.15),
              (-0.1, 0.34, 0.22, 0.2), (0.3, 0.33, 0.2, 0.19), (0.55, 0.31, 0.1, 0.08), (0.66, 0.31, 0.05, 0.035)]
    M.corpo_aquatico(perfil, cor)
    # mancha branco-rosada do peito e da barriga
    L.mancha((0, -0.3, 0.17), (0.12, 0.16, 0.03), 'pele_rosa', rot=(8, 0, 0))
    L.mancha((0.04, -0.05, 0.15), (0.09, 0.1, 0.025), 'branco')
    L.mancha((0, -0.84, 0.26), (0.05, 0.02, 0.045), 'focinho')
    L.par(L.mancha, (0.035, -0.82, 0.24), (0.02, 0.03, 0.025), 'focinho')
    L.olhos((0.085, -0.66, 0.33), 0.008)
    M.peitorais((0.13, -0.5, 0.24), 0.21, 0.07, cor, cai=40, recua=25, esp=0.025, forma='remo')
    M.caudal((0, 0.62, 0.31), 0.44, 0.4, cor, esp=0.035, forma='remo')


L.principal(__file__, construir)
