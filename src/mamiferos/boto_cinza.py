"""Boto-cinza nadando: golfinho pequeno e robusto de dorso cinza e ventre claro rosado, bico curto, nadadeira dorsal triangular baixa e faixa clara no flanco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Sotalia guianensis'
NOME = 'Boto-cinza'
NOME_EN = 'Guiana dolphin'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.0


def construir():
    cor = 'cinza'
    perfil = [(-0.92, 0.32, 0.02, 0.018), (-0.82, 0.32, 0.04, 0.035), (-0.72, 0.34, 0.09, 0.1),
              (-0.5, 0.35, 0.15, 0.16),
              (-0.1, 0.34, 0.17, 0.18), (0.3, 0.32, 0.1, 0.11), (0.6, 0.3, 0.035, 0.045), (0.7, 0.3, 0.02, 0.02)]
    M.corpo_aquatico(perfil, cor, ventre='rosa', ventre_dz=0.4, ventre_esc=(0.85, 0.68))
    # faixa clara no flanco
    L.par(L.mancha, (0.15, -0.2, 0.3), (0.02, 0.18, 0.04), 'cinza_claro', rot=(0, 70, 0))
    M.dorsal((0, 0.0, 0.5), 0.2, 0.11, cor, esp=0.02, forma='triangular')
    M.peitorais((0.12, -0.45, 0.25), 0.14, 0.07, cor, cai=35, recua=40, esp=0.015)
    M.caudal((0, 0.68, 0.3), 0.36, 0.13, cor, esp=0.015)
    L.olhos((0.085, -0.72, 0.33), 0.01)


L.principal(__file__, construir)
