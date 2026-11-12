"""Baleia-sei nadando: rorqual cinza-escuro uniforme com cicatrizes ovais claras, uma só crista no alto da cabeça pontuda, garganta clara e nadadeira dorsal alta e ereta mais à frente que nas outras baleias."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Balaenoptera borealis'
NOME = 'Baleia-sei'
NOME_EN = 'Sei whale'
CATEGORIA = 'EN'
TAMANHO_REAL = 16.0


def construir():
    cor = 'grafite'
    perfil = [(-1.0, 0.3, 0.035, 0.03), (-0.86, 0.31, 0.09, 0.08), (-0.6, 0.32, 0.15, 0.15), (-0.2, 0.33, 0.165, 0.17),
              (0.25, 0.32, 0.12, 0.125), (0.62, 0.3, 0.05, 0.055), (0.86, 0.29, 0.022, 0.025)]
    M.corpo_aquatico(perfil, cor, ventre='cinza_claro', ventre_sel=(1, 4), ventre_dz=0.45)
    # crista única no rostro
    L.tubo([(0, -0.97, 0.325), (0, -0.85, 0.385), (0, -0.7, 0.43)], [0.008, 0.015, 0.012], cor, lados=4)
    # dorsal alta e ereta
    M.dorsal((0, 0.3, 0.44), 0.1, 0.1, cor, esp=0.015, forma='falcada')
    M.peitorais((0.13, -0.5, 0.23), 0.16, 0.05, cor, cai=30, recua=40, esp=0.015)
    M.caudal((0, 0.83, 0.29), 0.42, 0.16, cor, esp=0.015)
    L.olhos((0.13, -0.72, 0.29), 0.011)
    # cicatrizes ovais claras
    rnd = random.Random(8)
    for _ in range(14):
        y = rnd.uniform(-0.5, 0.45)
        r = 0.16 if y < 0.25 else 0.11
        pos, rot = L.na_superficie((0, 0.33), (r, r), rnd.uniform(25, 155), y)
        L.mancha(pos, (0.015, 0.025, 0.008), 'cinza_claro', rot=rot)


L.principal(__file__, construir)
