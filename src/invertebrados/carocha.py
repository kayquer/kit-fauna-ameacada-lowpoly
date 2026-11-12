"""Carocha em pé: besouro grande preto-amarronzado de pronoto enorme e abaulado, cabeça pequena voltada para baixo, élitros curtos e pernas traseiras gigantes e curvas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Hypocephalus armatus'
NOME = 'Carocha'
NOME_EN = 'Mole-cricket beetle'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.08


def construir():
    cor, esc = 'invertebrados_preto_brilho', 'marrom_escuro'
    z = 0.2
    # élitros curtos e fundidos
    L.tubo([(0, 0.02, z + 0.06), (0, 0.1, z + 0.12), (0, 0.32, z + 0.12), (0, 0.48, z + 0.06), (0, 0.54, z + 0.02)],
           [(0.2, 0.08), (0.24, 0.14), (0.22, 0.13), (0.14, 0.08), 0], cor, lados=8)
    L.cano((0, 0.08, z + 0.26), (0, 0.48, z + 0.14), 0.006, esc, lados=3)
    # pronoto enorme, mais largo e alto que os élitros
    L.tubo([(0, -0.5, z + 0.02), (0, -0.44, z + 0.12), (0, -0.24, z + 0.17), (0, -0.04, z + 0.13), (0, 0.03, z + 0.06)],
           [(0.16, 0.08), (0.27, 0.16), (0.3, 0.2), (0.26, 0.16), (0.18, 0.08)], cor, lados=8)
    L.mancha((0.1, -0.26, z + 0.36), (0.07, 0.12, 0.01), 'grafite', rot=(0, -20, 0))   # reflexo
    # cabeça pequena, enfiada por baixo, com mandíbulas curtas
    L.tubo([(0, -0.52, z - 0.02), (0, -0.62, z - 0.06), (0, -0.68, z - 0.08)],
           [(0.1, 0.07), (0.09, 0.06), (0.06, 0.04)], esc, lados=6)
    L.par(L.cano, (0.05, -0.68, z - 0.09), (0.02, -0.78, z - 0.1), 0.025, esc, lados=4, r2=0)
    M.antena_cotovelo((0.06, -0.62, z - 0.03), (0.16, -0.7, z), (0.22, -0.8, z - 0.04), 0.012, esc)
    # pernas dianteiras e médias normais
    M.par_perna([(0.12, -0.4, z - 0.04), (0.28, -0.52, z + 0.06), (0.36, -0.66, 0.0)], 0.03, esc)
    M.par_perna([(0.14, -0.1, z - 0.04), (0.32, -0.08, z + 0.06), (0.42, -0.04, 0.0)], 0.03, esc)
    # pernas traseiras gigantes: fêmur grosso e tíbia longa curvada
    for s in (1, -1):
        L.tubo([(s * 0.14, 0.18, z - 0.02), (s * 0.3, 0.26, z + 0.08), (s * 0.44, 0.34, z + 0.14)],
               [0.05, 0.085, 0.06], cor, lados=6)
        L.tubo([(s * 0.44, 0.34, z + 0.14), (s * 0.56, 0.5, z + 0.1), (s * 0.58, 0.66, z - 0.02),
                (s * 0.5, 0.74, 0.0)], [0.045, 0.04, 0.035, 0.02], cor, lados=5)


L.principal(__file__, construir)
