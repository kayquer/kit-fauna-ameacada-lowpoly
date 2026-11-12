"""Peixe-anual (Nematolebias whitei) nadando: macho marrom-avermelhado escuro salpicado de pintas azul-perláceas, dorsal e anal grandes e recuadas com pintas e cauda arredondada pintada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Nematolebias whitei'
NOME = 'Peixe-anual'
NOME_EN = 'Rio pearlfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.07


def construir():
    c = M.peixe_pequeno(2.0, 0.34, 0.18, 'vinho', ventre='vermelho_escuro', cauda_tipo='arredondada',
                        cor_nadadeira='marrom_medio', dorsal_t=(.5, .86), anal_t=(.46, .86), dorsal_h=1.3,
                        anal_h=1.3, olho=0.05, iris='amarelo_ouro', forma='perca')
    # pintas azul-perláceas no corpo
    M.manchas(c, 26, (0.022, 0.022, 0.008), 'azul_celeste', -0.7, 0.85, ang=(-60, 80), seed=3)
    # pintas nas nadadeiras ímpares
    y0 = c.y0
    for i in range(5):
        y = y0 + 1.1 + i * 0.14
        L.par(L.mancha, (0.014, y, c.topo(y) + 0.18), (0.006, 0.025, 0.025), 'bege')
        L.par(L.mancha, (0.014, y, c.base(y) - 0.18), (0.006, 0.025, 0.025), 'bege')
    zc, rx, rz = c.em(c.y1)
    for dy, dz in ((0.2, 0.15), (0.3, -0.12), (0.4, 0.05)):
        L.par(L.mancha, (0.016, c.y1 + dy, zc + dz), (0.006, 0.03, 0.03), 'bege')


L.principal(__file__, construir)
