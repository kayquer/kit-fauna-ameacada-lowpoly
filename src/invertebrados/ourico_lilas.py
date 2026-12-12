"""Ouriço-lilás no fundo: carapaça esverdeada em cúpula achatada coberta de espinhos curtos lilases, com a boca embaixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Lytechinus variegatus'
NOME = 'Ouriço-lilás'
NOME_EN = 'Variegated sea urchin'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def construir():
    L.cupula(0.5, (0, 0, 0.04), 'invertebrados_teste_verde', lados=10, aneis=3, escala=(1, 1, 0.68))
    L.cilindro(0.5, 0.04, (0, 0, 0), 'invertebrados_teste_verde', lados=10)
    M.espinhos_esfera((0, 0, 0.04), 0.46, 110, 0.24, 'lilas', r=0.022, z_min=0.02, semente=4, escala=(1, 1, 0.68))
    M.espinhos_esfera((0, 0, 0.04), 0.46, 24, 0.21, 'branco', r=0.02, z_min=0.2, semente=9, escala=(1, 1, 0.68))


L.principal(__file__, construir)
