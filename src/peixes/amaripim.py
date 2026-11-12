"""Amaripim (tarpão) nadando: corpo prateado comprido de escamas grandes, dorso azul-acinzentado, boca virada para cima com o queixo saliente, olho grande, último raio da dorsal em filamento e cauda bem forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Megalops atlanticus'
NOME = 'Amaripim'
NOME_EN = 'Atlantic tarpon'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.5


def construir():
    c = M.peixe_perca(2.0, 0.36, 0.16, 'peixes_osseos_prata', ventre='branco', dorso='cinza_azulado',
                      cauda_tipo='forcada', cauda_comp=0.6, cauda_alt=0.5, cor_nadadeira='cinza_azulado',
                      olho=0.05, iris='prata_azulada',
                      dorsal_perfil=[(.46, 0), (.48, .8), (.56, .3), (.6, 0)],
                      anal_perfil=[(.68, 0), (.7, .6), (.84, .2), (.88, 0)])
    # filamento do último raio da dorsal
    y = c.y0 + 2.0 * 0.58
    L.cano((0, y, c.topo(y) + 0.08), (0, y + 0.45, c.topo(y) + 0.02), 0.012, 'cinza_azulado', lados=3, r2=0.004)
    # queixo saliente (boca virada para cima)
    zc, rx, rz = c.em(c.y0)
    L.lamina([(c.y0 + 0.2, zc - 0.12), (c.y0 - 0.06, zc + 0.02), (c.y0 - 0.02, zc + 0.06), (c.y0 + 0.18, zc - 0.06)],
             0.1, 'prata_azulada')
    # escamas grandes marcadas nos flancos
    M.grade_manchas(c, [-0.5 + 0.18 * i for i in range(7)], [-5, 30], (0.05, 0.06, 0.01), 'prata_azulada')


L.principal(__file__, construir)
