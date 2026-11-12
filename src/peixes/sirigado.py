"""Sirigado nadando: garoupa alongada pardo-acinzentada com manchas retangulares escuras em fileiras pelos flancos, cabeça comprida e cauda truncada de borda escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Mycteroperca bonaci'
NOME = 'Sirigado'
NOME_EN = 'Black grouper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.5


def construir():
    c = M.peixe_perca(2.0, 0.34, 0.19, 'pardo', ventre='bege', cauda_tipo='truncada', cor_nadadeira='marrom_medio',
                      olho=0.032, iris='ferrugem', boca_cor='marrom_escuro', cauda_borda='grafite',
                      dorsal_perfil=[(.27, 0), (.32, .4), (.56, .3), (.64, .45), (.86, .4), (.9, 0)])
    # manchas retangulares escuras em fileiras
    ys = [-0.6 + 0.2 * i for i in range(7)]
    M.grade_manchas(c, ys, [-15, 25, 62], (0.065, 0.075, 0.012), 'marrom_escuro')
    # reticulado bronze entre as manchas
    M.manchas(c, 8, (0.025, 0.025, 0.01), 'caramelo', -0.6, 0.65, ang=(-30, 75), seed=9)


L.principal(__file__, construir)
