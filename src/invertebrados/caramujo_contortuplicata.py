"""Caramujo da família das olivas deitado na areia: concha alongada e lisa em forma de azeitona, cinza-oliva com riscos pardos, espira curta e pontuda e abertura longa e estreita."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Olivancillaria contortuplicata'
NOME = 'Caramujo'
NOME_EN = 'Olive snail'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.06


def construir():
    ol, z = 'invertebrados_concha_oliva', 0.2
    # corpo da concha: frente (canal) em −Y, espira em +Y
    L.tubo([(0, -0.56, z - 0.02), (0, -0.46, z), (0, -0.2, z + 0.01), (0, 0.15, z + 0.01), (0, 0.36, z),
            (0, 0.42, z)], [(0.07, 0.06), (0.16, 0.15), (0.21, 0.2), (0.21, 0.2), (0.16, 0.15), (0.12, 0.11)],
           ol, lados=8)
    # espira curta em degraus
    L.cano((0, 0.42, z), (0, 0.5, z), 0.11, 'invertebrados_concha_clara', lados=8, r2=0.07)
    L.cano((0, 0.5, z), (0, 0.6, z), 0.07, 'marrom_medio', lados=8, r2=0)
    L.cano((0, 0.36, z + 0.0), (0, 0.42, z), 0.165, 'invertebrados_concha_clara', lados=8, r2=0.125)
    # abertura longa e estreita no flanco
    pos, rot = L.na_superficie((0, z), (0.19, 0.18), 8, -0.08)
    L.mancha(pos, (0.02, 0.4, 0.03), 'marrom_escuro', rot=rot)
    rnd = random.Random(2)
    for _ in range(14):
        pos, rot = L.na_superficie((0, z + 0.005), (0.2, 0.19), rnd.uniform(30, 150), rnd.uniform(-0.3, 0.12))
        L.mancha(pos, (0.022, 0.06, 0.016), 'pardo', rot=rot)


L.principal(__file__, construir)
