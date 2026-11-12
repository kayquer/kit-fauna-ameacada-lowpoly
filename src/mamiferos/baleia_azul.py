"""Baleia-azul nadando: corpo enorme e esguio cinza-azulado salpicado de manchas claras, cabeça larga em U com pregas claras na garganta, nadadeira dorsal minúscula bem para trás e caudal larga."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Balaenoptera musculus'
NOME = 'Baleia-azul'
NOME_EN = 'Blue whale'
CATEGORIA = 'CR'
TAMANHO_REAL = 25.0


def construir():
    cor = 'mamiferos_gerais_baleia_azul'
    perfil = [(-1.0, 0.3, 0.07, 0.03), (-0.9, 0.31, 0.13, 0.07), (-0.7, 0.32, 0.16, 0.13), (-0.3, 0.33, 0.165, 0.155),
              (0.2, 0.33, 0.13, 0.13), (0.6, 0.31, 0.065, 0.065), (0.86, 0.28, 0.025, 0.025)]
    M.corpo_aquatico(perfil, cor, ventre='cinza_claro', ventre_sel=(1, 4), ventre_dz=0.45)
    # pregas da garganta (listras claras)
    for x in (-0.06, -0.02, 0.02, 0.06):
        L.cano((x, -0.88, 0.26), (x * 1.2, -0.35, 0.18), 0.008, 'cinza_azulado', lados=3)
    # dorsal minúscula bem para trás, peitorais finas, caudal larga
    M.dorsal((0, 0.5, 0.39), 0.08, 0.035, cor, esp=0.015, forma='triangular')
    M.peitorais((0.13, -0.55, 0.24), 0.2, 0.06, cor, cai=30, recua=40, esp=0.015)
    M.caudal((0, 0.83, 0.28), 0.5, 0.18, cor, esp=0.015)
    # crista do espiráculo e olhos
    L.mancha((0, -0.72, 0.45), (0.03, 0.06, 0.015), cor)
    L.olhos((0.14, -0.73, 0.28), 0.012)
    # salpicado claro (padrão mosqueado)
    rnd = random.Random(5)
    for _ in range(18):
        y = rnd.uniform(-0.6, 0.55)
        pos, rot = L.na_superficie((0, 0.33), (0.15 if y < 0.2 else 0.11, 0.15 if y < 0.2 else 0.11),
                                   rnd.uniform(20, 160), y)
        L.mancha(pos, (0.025, 0.04, 0.008), 'prata_azulada', rot=rot)


L.principal(__file__, construir)
