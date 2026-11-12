"""Cachalote nadando: cabeça enorme em bloco (um terço do corpo), mandíbula inferior estreita e clara, pele cinza-amarronzada enrugada, corcova no lugar da dorsal e fileira de calombos até a cauda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Physeter macrocephalus'
NOME = 'Cachalote'
NOME_EN = 'Sperm whale'
CATEGORIA = 'VU'
TAMANHO_REAL = 16.0


def construir():
    cor = 'mamiferos_gerais_cachalote'
    perfil = [(-1.0, 0.36, 0.13, 0.17), (-0.97, 0.36, 0.17, 0.22), (-0.45, 0.35, 0.2, 0.24), (-0.1, 0.33, 0.19, 0.21),
              (0.3, 0.3, 0.12, 0.13), (0.62, 0.28, 0.05, 0.055), (0.8, 0.27, 0.025, 0.025)]
    M.corpo_aquatico(perfil, cor, lados=6)
    # mandíbula inferior estreita, clara por dentro
    L.tubo([(0, -0.88, 0.13), (0, -0.6, 0.11), (0, -0.4, 0.13)], [(0.03, 0.025), (0.045, 0.035), (0.05, 0.04)],
           'cinza_claro', lados=5)
    L.cano((0, -0.86, 0.15), (0, -0.42, 0.15), 0.02, 'branco', lados=4)
    # corcova dorsal e calombos até a cauda
    M.dorsal((0, 0.1, 0.52), 0.14, 0.06, cor, esp=0.04, forma='corcova')
    for y, z in ((0.26, 0.42), (0.36, 0.39), (0.46, 0.355), (0.55, 0.33)):
        L.mancha((0, y, z), (0.02, 0.03, 0.02), cor)
    # rugas (sulcos escuros no flanco)
    for y in (-0.05, 0.08, 0.2):
        L.par(L.mancha, (0.17, y, 0.33), (0.01, 0.06, 0.03), 'grafite', rot=(0, 75, 0))
    M.peitorais((0.15, -0.42, 0.2), 0.11, 0.05, cor, cai=35, recua=35, esp=0.015, forma='remo')
    M.caudal((0, 0.78, 0.27), 0.4, 0.16, cor, esp=0.015)
    L.olhos((0.18, -0.45, 0.24), 0.012)


L.principal(__file__, construir)
