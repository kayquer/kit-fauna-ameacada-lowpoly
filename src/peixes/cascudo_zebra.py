"""Cascudo-zebra nadando junto ao fundo: cascudo pequeno branco com listras pretas largas ao longo do corpo e da cabeça, faixas pretas na dorsal e na cauda e olhos azulados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hypancistrus zebra'
NOME = 'Cascudo zebra'
NOME_EN = 'Zebra pleco'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.08


def construir():
    c = M.cascudo(2.0, 0.26, 0.28, 'branco', cor_nadadeira='branco', olho=0.035, boca_cor='cinza_claro', iris='azul_celeste')
    # listras pretas ao longo do corpo
    for a in (8, 42, 78):
        M.listra(c, a, -0.75, 0.95, 0.035, 'preto', n=6, esp=0.006)
    # faixas pretas atravessando o focinho e a cauda
    M.faixa(c, c.y0 + 0.1, 0.07, 'preto')
    M.faixa(c, 0.82, 0.08, 'preto')
    zc, rx, rz = c.em(c.y1)
    for dy in (0.16, 0.34):
        L.lamina([(c.y1 + dy, zc - 0.27), (c.y1 + dy + 0.06, zc - 0.27), (c.y1 + dy + 0.06, zc + 0.27),
                  (c.y1 + dy, zc + 0.27)], 0.045, 'preto')
    y = c.y0 + 0.75
    L.lamina([(y, c.topo(y)), (y + 0.08, c.topo(y)), (y + 0.06, c.topo(y) + 0.25), (y - 0.01, c.topo(y) + 0.27)],
             0.03, 'preto')


L.principal(__file__, construir)
