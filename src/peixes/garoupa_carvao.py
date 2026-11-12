"""Garoupa-carvão nadando: garoupa enorme de corpo alto cinza-carvão quase preto, cabeça grande, segundo espinho da dorsal bem mais alto que os outros e cauda truncada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hyporthodus nigritus'
NOME = 'Garoupa-carvão'
NOME_EN = 'Warsaw grouper'
CATEGORIA = 'EN'
TAMANHO_REAL = 2.3


def construir():
    c = M.peixe_perca(2.0, 0.52, 0.26, 'grafite', ventre='cinza', forma='alto', cauda_tipo='truncada',
                      cauda_comp=0.42, cor_nadadeira='preto', olho=0.04, iris='cinza_claro', boca_cor='preto',
                      dorsal_perfil=[(.24, 0), (.27, .35), (.3, .9), (.33, .4), (.56, .32), (.62, .42), (.86, .4),
                                     (.9, 0)])
    # lábio inferior grosso e manchas mais claras desbotadas
    M.manchas(c, 10, (0.07, 0.09, 0.012), 'cinza_azulado', -0.5, 0.6, ang=(-15, 60), seed=4)
    zc, rx, rz = c.em(c.y0)
    L.caixa((0.2, 0.1, 0.06), (0, c.y0 + 0.04, zc - 0.16), 'grafite')


L.principal(__file__, construir)
