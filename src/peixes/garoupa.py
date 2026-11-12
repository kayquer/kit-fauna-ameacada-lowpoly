"""Garoupa nadando: corpo robusto marrom-avermelhado com grandes manchas claras esbranquiçadas em fileiras, pintinhas pretas na cabeça, segundo espinho da dorsal alto e nadadeiras de borda escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Epinephelus morio'
NOME = 'Garoupa'
NOME_EN = 'Red grouper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.25


def construir():
    c = M.peixe_perca(2.0, 0.44, 0.22, 'terra_vermelha', ventre='peixes_osseos_pargo_ventre', cauda_tipo='truncada',
                      cor_nadadeira='marrom_medio', olho=0.04, iris='laranja', boca_cor='marrom_escuro', cauda_borda='marrom_escuro',
                      dorsal_perfil=[(.26, 0), (.29, .66), (.33, .5), (.55, .38), (.64, .48), (.86, .44), (.9, 0)])
    # manchas claras grandes em fileiras (padrão da garoupa)
    M.grade_manchas(c, [-0.5, -0.2, 0.1, 0.4], [10, 50], (0.08, 0.1, 0.014), 'bege')
    # pintinhas pretas ao redor do olho
    M.manchas(c, 8, (0.012, 0.012, 0.006), 'preto', c.y0 + 0.12, c.y0 + 0.35, ang=(-10, 55), seed=3)


L.principal(__file__, construir)
