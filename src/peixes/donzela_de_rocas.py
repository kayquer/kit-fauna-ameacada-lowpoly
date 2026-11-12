"""Donzela-de-Rocas nadando: donzela pequena de corpo alto, metade de cima azul-cobalto e metade de baixo amarelo-alaranjada, nadadeiras de baixo e cauda alaranjadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Stegastes rocasensis'
NOME = 'Donzela-de-Rocas'
NOME_EN = 'Rocas gregory'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def construir():
    c = M.peixe_perca(2.0, 0.55, 0.2, 'laranja_vivo', dorso='azul_cobalto', forma='alto', cauda_tipo='emarginada',
                      cauda_comp=0.45, cauda_alt=0.45, cor_nadadeira='laranja_vivo', olho=0.05, iris='amarelo_ouro',
                      dorsal_perfil=[(.2, 0), (.25, .3), (.6, .32), (.78, .5), (.9, .3), (.92, 0)],
                      anal_perfil=[(.62, 0), (.68, .5), (.86, .45), (.9, 0)])
    # dorsal azul por cima (as manchas do dorso escondem a base laranja)
    y0 = c.y0
    M.dorsal(c, [(y0 + 0.4, 0), (y0 + 0.5, 0.18), (y0 + 1.2, 0.18), (y0 + 1.56, 0.28), (y0 + 1.8, 0.16),
                 (y0 + 1.84, 0)], 'azul_cobalto', esp=0.03)
    M.manchas(c, 10, (0.08, 0.1, 0.015), 'azul_cobalto', -0.7, 0.6, ang=(45, 88), seed=3)


L.principal(__file__, construir)
