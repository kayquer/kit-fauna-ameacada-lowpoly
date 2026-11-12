"""Cação-anjo-espinhudo pousado no fundo: tubarão achatado como raia, cabeça larga e arredondada separada das peitorais triangulares por um entalhe, pardo-areia com pintinhas claras e escuras, fileira de espinhos no meio das costas e cauda com duas dorsais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Squatina guggenheim'
NOME = 'Cação-anjo-espinhudo'
NOME_EN = 'Angular angel shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.9


def construir():
    meio = [(0, -0.62), (0.1, -0.61), (0.155, -0.56), (0.15, -0.48), (0.13, -0.45), (0.33, -0.27), (0.39, -0.12),
            (0.3, -0.07), (0.18, -0.06), (0.16, 0.0), (0.27, 0.14), (0.21, 0.2), (0.08, 0.2), (0, 0.18)]
    d = M.disco(meio, 0.07, 'areia', anel=0.5, centro=(0, -0.2))
    d.pintas(14, 0.012, 'pinta', semente=2)
    d.pintas(12, 0.01, 'pardo_escuro', semente=5)
    d.olhos(0.06, -0.52, 0.014)
    M.espinhos([d.em(0, y) for y in (-0.42, -0.32, -0.22, -0.12, -0.02, 0.08)], 0.022, 0.007, 'bege')
    M.cauda_grossa(0.1, 0.75, 0.055, 'areia', dorsais=2, caudal_alt=0.075, d_alt=0.07, larg=0.07,
                   ventre='ventre')


L.principal(__file__, construir)
