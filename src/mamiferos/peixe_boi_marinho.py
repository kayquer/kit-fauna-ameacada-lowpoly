"""Peixe-boi-marinho nadando: corpo cinza roliço e enrugado, focinho rombudo com cerdas, nadadeiras peitorais curtas e cauda larga e arredondada em forma de remo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Trichechus manatus'
NOME = 'Peixe-boi-marinho'
NOME_EN = 'West Indian manatee'
CATEGORIA = 'EN'
TAMANHO_REAL = 3.5


def construir():
    cor = 'mamiferos_gerais_peixe_boi'
    perfil = [(-0.82, 0.27, 0.06, 0.06), (-0.75, 0.29, 0.11, 0.1), (-0.6, 0.31, 0.15, 0.14), (-0.45, 0.33, 0.19, 0.18),
              (-0.1, 0.34, 0.27, 0.25), (0.3, 0.33, 0.25, 0.23), (0.55, 0.31, 0.12, 0.09), (0.66, 0.31, 0.06, 0.04)]
    M.corpo_aquatico(perfil, cor, ventre='cinza_claro', ventre_dz=0.45, ventre_esc=(0.8, 0.6))
    # focinho rombudo com disco de cerdas
    L.mancha((0, -0.84, 0.26), (0.06, 0.02, 0.05), 'grafite')
    L.par(L.mancha, (0.04, -0.82, 0.24), (0.025, 0.03, 0.03), 'grafite')
    L.olhos((0.1, -0.66, 0.33), 0.009)
    # rugas
    for y in (-0.3, -0.15, 0.0, 0.15, 0.3):
        L.par(L.mancha, (0.25 if abs(y) < 0.2 else 0.22, y, 0.36), (0.01, 0.03, 0.05), 'cinza', rot=(0, 75, 0))
    # peitorais curtas e largas
    M.peitorais((0.15, -0.5, 0.24), 0.2, 0.08, cor, cai=40, recua=25, esp=0.03, forma='remo')
    M.caudal((0, 0.62, 0.31), 0.5, 0.45, cor, esp=0.04, forma='remo')


L.principal(__file__, construir)
