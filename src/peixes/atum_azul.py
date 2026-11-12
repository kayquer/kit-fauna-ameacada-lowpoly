"""Atum-azul nadando: corpo fusiforme roliço de dorso azul-marinho e flancos e ventre prateados, duas dorsais, pínulas amarelas até a cauda, peitorais curtas e cauda em meia-lua rígida."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Thunnus thynnus'
NOME = 'Atum-azul'
NOME_EN = 'Atlantic bluefin tuna'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.0


def construir():
    c = M.corpo(M.perfil(2.0, 0.34, 0.27, 'fusiforme'), 'peixes_osseos_prata', dorso='peixes_osseos_atum',
                faixa_ventre=0.38, lados=10)
    y0 = c.y0
    M.dorsal(c, [(y0 + 0.62, 0), (y0 + 0.66, 0.24), (y0 + 0.9, 0.06), (y0 + 0.95, 0)], 'peixes_osseos_atum')
    M.dorsal(c, [(y0 + 1.05, 0), (y0 + 1.12, 0.22), (y0 + 1.22, 0.05), (y0 + 1.25, 0)], 'grafite')
    M.anal(c, [(y0 + 1.15, 0), (y0 + 1.2, 0.2), (y0 + 1.3, 0.05), (y0 + 1.32, 0)], 'cinza')
    M.cauda(c, 'lunada', 0.5, 0.62, 'peixes_osseos_atum', esp=0.03)
    M.peitoral(c, y0 + 0.5, 0.36, 0.14, 'peixes_osseos_atum', abre=30, dz=0.0, forma='longa')
    M.pelvica(c, y0 + 0.55, 0.16, 0.1, 'grafite')
    M.olhos(c, y0 + 0.22, 0.04, ang=20, iris='prata_azulada')
    # pínulas amarelas no dorso e no ventre, do fim das dorsais até o pedúnculo
    for i in range(7):
        y = y0 + 1.36 + i * 0.09
        L.mancha((0, y, c.topo(y)), (0.012, 0.03, 0.045), 'amarelo_ouro', rot=(0, 0, 0))
        L.mancha((0, y, c.base(y)), (0.012, 0.03, 0.04), 'amarelo_ouro', rot=(0, 0, 0))
    # quilha lateral do pedúnculo
    zc, rx, rz = c.em(c.y1 - 0.05)
    L.par(L.mancha, (rx * 1.2, c.y1 - 0.06, zc), (0.04, 0.12, 0.03), 'grafite')
    # boca
    M.boca(c, 0.08, 0.025, 'grafite', dz=-0.1)


L.principal(__file__, construir)
