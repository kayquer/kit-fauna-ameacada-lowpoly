"""Cascudo-tigre-de-ouro nadando junto ao fundo: cascudo pequeno amarelo-dourado com faixas pretas largas atravessando o corpo, a cabeça e a cauda, como um tigre."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Peckoltia compta'
NOME = 'Cascudo-tigre-de-ouro'
NOME_EN = 'Golden tiger pleco'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.12


def construir():
    c = M.cascudo(2.0, 0.26, 0.28, 'amarelo_claro', cor_nadadeira='amarelo_claro', olho=0.03, boca_cor='bege')
    # faixas pretas transversais
    for y in (-0.72, -0.42, -0.1, 0.22, 0.52, 0.82):
        M.faixa(c, y, 0.13, 'preto')
    zc, rx, rz = c.em(c.y1)
    for dy in (0.14, 0.32):
        L.lamina([(c.y1 + dy, zc - 0.27), (c.y1 + dy + 0.07, zc - 0.27), (c.y1 + dy + 0.07, zc + 0.27),
                  (c.y1 + dy, zc + 0.27)], 0.045, 'preto')
    y = c.y0 + 0.75
    L.lamina([(y, c.topo(y)), (y + 0.1, c.topo(y)), (y + 0.08, c.topo(y) + 0.26), (y, c.topo(y) + 0.28)],
             0.03, 'preto')


L.principal(__file__, construir)
