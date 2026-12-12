"""Coral-cérebro-da-bahia: colônia maciça em cúpula, creme-acinzentada, coberta de cálices poligonais marcados por sulcos marrom-esverdeados."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Mussismilia braziliensis'
NOME = 'Coral-cérebro-da-bahia'
NOME_EN = 'Bahia brain coral'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.5


def construir():
    alt = 0.72
    L.cupula(0.5, (0, 0, 0.06), 'invertebrados_coral_creme', lados=12, aneis=4, escala=(1, 1, alt))
    L.cilindro(0.5, 0.06, (0, 0, 0), 'invertebrados_coral_marrom', lados=12, r_topo=0.5)
    # cálices: anéis de manchas escuras (sulcos) espalhados na cúpula
    ga = math.pi * (3 - math.sqrt(5))
    n = 46
    for k in range(n):
        zz = 1 - (k + 0.5) / n
        if zz < 0.08:
            continue
        rr = math.sqrt(1 - zz * zz)
        th = ga * k
        nx, ny = rr * math.cos(th), rr * math.sin(th)
        p = (nx * 0.485, ny * 0.485, 0.06 + zz * 0.485 * alt)   # um pouco para dentro: a cúpula é facetada
        incl = math.degrees(math.acos(max(-1, min(1, zz))))
        L.mancha(p, (0.05, 0.05, 0.02), 'invertebrados_coral_verde',
                 rot=(0, incl, math.degrees(th)))


L.principal(__file__, construir)
