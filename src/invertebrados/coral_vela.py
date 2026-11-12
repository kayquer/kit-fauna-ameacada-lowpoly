"""Coral-vela: colônia baixa de tubos cilíndricos agrupados, cinza-amarronzados, cada um com um pólipo grande e redondo creme de centro esverdeado no topo."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Mussismilia harttii'
NOME = 'Coral-vela'
NOME_EN = "Hartt's star coral"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.4


def construir():
    L.cupula(0.62, (0, 0, 0), 'invertebrados_coral_marrom', lados=8, aneis=2, escala=(1, 0.85, 0.32))
    rnd = random.Random(11)
    pontos = [(0, 0)]
    pontos += [(0.27 * math.cos(2 * math.pi * k / 6), 0.24 * math.sin(2 * math.pi * k / 6)) for k in range(6)]
    pontos += [(0.5 * math.cos(2 * math.pi * (k + 0.5) / 7), 0.42 * math.sin(2 * math.pi * (k + 0.5) / 7))
               for k in range(7)]
    for x, y in pontos:
        dist = math.hypot(x, y)
        h = 0.46 - dist * 0.42 + rnd.uniform(-0.04, 0.04)
        r = rnd.uniform(0.085, 0.105)
        L.cilindro(r, h, (x, y, 0.0), 'invertebrados_coral_cinza', lados=6, r_topo=r * 1.1)
        L.cilindro(r * 1.18, 0.035, (x, y, h), 'invertebrados_coral_creme', lados=6)
        L.mancha((x, y, h + 0.035), (r * 0.45, r * 0.45, 0.01), 'invertebrados_coral_verde')


L.principal(__file__, construir)
