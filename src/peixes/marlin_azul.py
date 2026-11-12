"""Marlin-azul nadando: corpo fusiforme azul-cobalto escuro com ventre prateado e listras verticais azul-claras, bico longo, primeira dorsal alta e pontuda, peitorais em foice e cauda em meia-lua enorme."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Makaira nigricans'
NOME = 'Marlin-azul'
NOME_EN = 'Atlantic blue marlin'
CATEGORIA = 'EN'
TAMANHO_REAL = 4.5


def construir():
    c = M.peixe_bico(2.0, 0.26, 0.17, 'peixes_osseos_marlin', 'peixes_osseos_prata', 0.7, 'azul_escuro',
                     [(.14, 0), (.15, 1.45), (.24, .55), (.35, .22), (.62, .12), (.66, 0)])
    # listras verticais azul-claras
    for y in (-0.55, -0.4, -0.25, -0.1, 0.05, 0.2, 0.35):
        M.barra(c, y, 0.04, 'azul_celeste', ang=(-20, 70), n=4, esp=0.008)


L.principal(__file__, construir)
