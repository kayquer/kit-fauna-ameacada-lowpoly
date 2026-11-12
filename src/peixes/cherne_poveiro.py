"""Cherne-poveiro nadando: corpo pesado cinza-pardo com manchas mais claras, cabeça grande de testa óssea, maxilar de baixo saliente, dorsal espinhosa robusta e cauda truncada de borda clara."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Polyprion americanus'
NOME = 'Cherne-poveiro'
NOME_EN = 'Wreckfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.1


def construir():
    c = M.peixe_perca(2.0, 0.46, 0.22, 'peixes_osseos_cinza_garoupa', ventre='cinza_claro', cauda_tipo='truncada',
                      cauda_comp=0.42, cor_nadadeira='cinza_azulado', olho=0.045, iris='cinza_claro', cauda_borda='branco',
                      dorsal_perfil=[(.26, 0), (.3, .5), (.5, .45), (.58, .3), (.64, .5), (.84, .45), (.88, 0)])
    zc, rx, rz = c.em(c.y0)
    # maxilar de baixo saliente
    L.lamina([(c.y0 + 0.25, zc - 0.2), (c.y0 - 0.08, zc - 0.1), (c.y0 - 0.07, zc - 0.03), (c.y0 + 0.2, zc - 0.08)],
             0.16, 'cinza_azulado')
    # crista óssea da testa
    L.lamina([(c.y0 + 0.1, c.topo(c.y0 + 0.1) - 0.05), (c.y0 + 0.2, c.topo(c.y0 + 0.2) + 0.03),
              (c.y0 + 0.45, c.topo(c.y0 + 0.45) + 0.01), (c.y0 + 0.45, c.topo(c.y0 + 0.45) - 0.06)],
             0.06, 'cinza_azulado')
    # manchas claras difusas
    M.manchas(c, 14, (0.08, 0.1, 0.012), 'cinza', -0.6, 0.7, ang=(-10, 70), seed=8)


L.principal(__file__, construir)
