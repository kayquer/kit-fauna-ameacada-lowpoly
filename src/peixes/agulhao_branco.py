"""Agulhão-branco nadando: marlin menor de dorso azul-escuro e flancos branco-prateados, bico fino, primeira dorsal de ponta arredondada com pintas escuras, anal também arredondada e cauda em meia-lua."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Kajikia albida'
NOME = 'Agulhão-branco'
NOME_EN = 'Atlantic white marlin'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.8


def construir():
    c = M.peixe_bico(2.0, 0.22, 0.14, 'azul_escuro', 'branco', 0.6, 'azul_cobalto',
                     [(.14, 0), (.15, 1.0), (.2, 1.25), (.25, 1.0), (.33, .5), (.62, .2), (.66, 0)])
    # pintas escuras na primeira dorsal
    y0 = c.y0
    for i, (dy, dz) in enumerate(((0.32, 0.12), (0.4, 0.2), (0.48, 0.14), (0.58, 0.1))):
        y = y0 + dy
        L.par(L.mancha, (0.014, y, c.topo(y) + dz), (0.006, 0.025, 0.025), 'preto')
    # linha prateada separando dorso e flanco
    M.listra(c, 25, -0.65, 0.6, 0.015, 'prata_azulada', n=5)


L.principal(__file__, construir)
