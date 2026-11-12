"""Miragaia nadando: corpo alto de dorso arqueado e ventre reto, prateado-acinzentado com quatro a cinco faixas verticais escuras, barbilhões curtos no queixo e nadadeiras escuras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Pogonias cromis'
NOME = 'Miragaia'
NOME_EN = 'Black drum'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.7


def construir():
    sec = M.perfil(2.0, 0.55, 0.22, 'alto')
    # dorso arqueado e ventre mais reto: sobe o centro no meio do corpo
    sec = [(y, zc + rz * 0.15 if 0.2 < (y + 1) / 2 < 0.8 else zc, rx, rz) for y, zc, rx, rz in sec]
    c = M.corpo(sec, 'cinza_claro', ventre='prata')
    y0 = c.y0
    M.dorsal(c, [(y0 + 0.5, 0), (y0 + 0.56, 0.4), (y0 + 0.85, 0.25), (y0 + 0.9, 0.08), (y0 + 1.5, 0.22),
                 (y0 + 1.7, 0)], 'grafite')
    M.anal(c, [(y0 + 1.3, 0), (y0 + 1.36, 0.3), (y0 + 1.55, 0.2), (y0 + 1.6, 0)], 'grafite')
    M.cauda(c, 'truncada', 0.45, 0.42, 'grafite')
    M.peitoral(c, y0 + 0.55, 0.38, 0.22, 'grafite')
    M.pelvica(c, y0 + 0.6, 0.3, 0.2, 'grafite')
    M.olhos(c, y0 + 0.22, 0.045, ang=35, iris='cinza')
    # faixas verticais escuras
    for y in (-0.5, -0.15, 0.2, 0.55):
        M.faixa(c, y, 0.13, 'grafite')
    # barbilhões curtos sob o queixo
    zc, rx, rz = c.em(y0 + 0.08)
    for i in range(3):
        x = 0.03 + 0.05 * i
        y = y0 + 0.08 + 0.07 * i
        L.par(L.cano, (x, y, zc - rz * 0.9), (x + 0.02, y + 0.03, zc - rz - 0.08), 0.012, 'cinza', lados=3, r2=0.004)


L.principal(__file__, construir)
