"""Caramujo da família das olivas rastejando na areia: pé largo e claro saindo da concha, sifão erguido para a frente, concha alongada e lisa em forma de azeitona, cinza-oliva com riscos pardos, espira curta e pontuda e abertura longa e estreita."""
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
    ol, z = 'invertebrados_concha_oliva', 0.24
    # pé largo e claro rastejando na areia, saindo bem à frente da concha
    L.tubo([(0, -0.72, 0.03), (0, -0.55, 0.05), (0, -0.2, 0.06), (0, 0.2, 0.055), (0, 0.38, 0.035)],
           [(0.1, 0.03), (0.22, 0.05), (0.27, 0.06), (0.24, 0.055), (0.12, 0.03)], 'creme', lados=8)
    # sifão erguido para a frente (tubo do caramujo vivo)
    L.tubo([(0.0, -0.46, z - 0.02), (0.0, -0.62, z + 0.06), (0.0, -0.7, z + 0.16)], [0.035, 0.03, 0.026],
           'creme', lados=5)
    # concha em azeitona: cilindro comprido de pontas afinadas; frente (canal) em −Y, espira em +Y
    L.tubo([(0, -0.52, z - 0.03), (0, -0.44, z), (0, -0.2, z + 0.01), (0, 0.15, z + 0.01), (0, 0.34, z),
            (0, 0.4, z)], [(0.06, 0.07), (0.15, 0.16), (0.19, 0.2), (0.19, 0.2), (0.15, 0.16), (0.12, 0.13)],
           ol, lados=8)
    # espira curta e pontuda em degraus (calo claro na sutura)
    L.cano((0, 0.34, z), (0, 0.42, z), 0.15, 'invertebrados_concha_clara', lados=8, r2=0.11)
    L.cano((0, 0.42, z), (0, 0.5, z), 0.1, 'invertebrados_concha_clara', lados=8, r2=0.06)
    L.cano((0, 0.5, z), (0, 0.6, z), 0.06, 'marrom_medio', lados=8, r2=0)
    # abertura longa e estreita no flanco
    pos, rot = L.na_superficie((0, z), (0.17, 0.18), 10, -0.1)
    L.mancha(pos, (0.025, 0.36, 0.035), 'marrom_escuro', rot=rot)
    # riscos pardos em zigue-zague
    rnd = random.Random(2)
    for _ in range(14):
        pos, rot = L.na_superficie((0, z + 0.005), (0.18, 0.19), rnd.uniform(40, 160), rnd.uniform(-0.3, 0.12))
        L.mancha(pos, (0.022, 0.06, 0.016), 'pardo', rot=rot)
    # tentáculos curtos
    L.par(L.cano, (0.08, -0.6, 0.05), (0.15, -0.72, 0.07), 0.012, 'creme', lados=3, r2=0.004)

L.principal(__file__, construir)
