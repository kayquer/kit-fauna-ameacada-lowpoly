"""Caranha nadando: pargo grande e robusto cinza-prateado de dorso escuro, lábios grossos rosados, pélvicas avermelhadas, cabeça grande, anal arredondada e cauda pouco forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Lutjanus cyanopterus'
NOME = 'Caranha'
NOME_EN = 'Cubera snapper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.6


def construir():
    c = M.peixe_perca(2.0, 0.44, 0.2, 'cinza', ventre='cinza_claro', dorso='grafite', cauda_tipo='emarginada',
                      cauda_comp=0.45, cauda_alt=0.4, cor_nadadeira='grafite', olho=0.04, iris='vermelho_escuro',
                      dorsal_perfil=[(.28, 0), (.33, .38), (.58, .3), (.66, .34), (.86, .28), (.9, 0)],
                      anal_perfil=[(.64, 0), (.7, .42), (.8, .38), (.85, 0)])
    # lábios grossos
    zc, rx, rz = c.em(c.y0)
    L.caixa((0.14, 0.08, 0.05), (0, c.y0 + 0.01, zc - 0.06), 'peixes_osseos_rosa_salmao')
    L.caixa((0.12, 0.07, 0.03), (0, c.y0 + 0.02, zc - 0.1), 'grafite')
    M.pelvica(c, c.y0 + 0.62, 0.25, 0.18, 'peixes_osseos_rosa_salmao')


L.principal(__file__, construir)
