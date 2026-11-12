"""Anêmona-gigante presa ao fundo: coluna alaranjada curta e coroa de muitos tentáculos grossos creme, curvados para fora, com as pontas rosa-arroxeadas."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Condylactis gigantea'
NOME = 'Anêmona-gigante'
NOME_EN = 'Giant Caribbean sea anemone'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    L.cilindro(0.26, 0.3, (0, 0, 0), 'invertebrados_coluna', lados=8, r_topo=0.3)
    L.cilindro(0.28, 0.02, (0, 0, 0.3), 'verde_agua', lados=8)          # disco oral
    L.cone(0.06, 0.04, (0, 0, 0.32), 'invertebrados_coluna', lados=5)   # boca
    rnd = random.Random(5)
    tent, ponta = 'invertebrados_tentaculo', 'invertebrados_ponta_rosa'
    for anel, n, r0, comp, sobe in ((0, 13, 0.24, 0.62, 0.3), (1, 8, 0.12, 0.5, 0.42)):
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * anel) / n + rnd.uniform(-0.1, 0.1)
            d = (math.cos(a), math.sin(a))
            c = comp * rnd.uniform(0.85, 1.1)
            p0 = (d[0] * r0, d[1] * r0, 0.31)
            p1 = (d[0] * (r0 + c * 0.35), d[1] * (r0 + c * 0.35), 0.31 + c * sobe)
            p2 = (d[0] * (r0 + c * 0.75), d[1] * (r0 + c * 0.75), 0.31 + c * sobe * 1.1)
            p3 = (d[0] * (r0 + c * 0.95), d[1] * (r0 + c * 0.95), 0.31 + c * sobe * 0.8)
            L.tubo([p0, p1, p2], [0.05, 0.045, 0.04], tent, lados=4)
            L.cano(p2, p3, 0.04, ponta, lados=4, r2=0.015)


L.principal(__file__, construir)
