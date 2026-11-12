"""Bagre-branco nadando: bagre marinho cinza-prateado de ventre branco, placa óssea na nuca, espinho alto na dorsal, três pares de barbilhões curtos e cauda profundamente forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Genidens barbus'
NOME = 'Bagre-branco'
NOME_EN = 'White sea catfish'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.2


def construir():
    c = M.bagre(2.0, 0.3, 0.24, 'peixes_osseos_bagre', ventre='branco', cor_nadadeira='cinza', barb_comp=0.3,
                olho=0.03, dorsal_alt=1.0, barb_cor='branco')
    # escudo ósseo na nuca
    y = c.y0 + 0.3
    pos, rot = c.sup(90, y, 0.98)
    L.mancha(pos, (0.1, 0.22, 0.03), 'cinza', rot=rot)
    # cauda mais forcada e alta por cima da padrão
    M.cauda(c, 'forcada', 0.55, 0.4, 'cinza', esp=0.035)


L.principal(__file__, construir)
