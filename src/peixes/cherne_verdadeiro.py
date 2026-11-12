"""Cherne-verdadeiro nadando: garoupa de corpo alto marrom-escuro quase preto salpicado de pintas brancas em fileiras, dorsal espinhosa alta, pélvicas pretas e cauda clara arredondada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hyporthodus niveatus'
NOME = 'Cherne-verdadeiro'
NOME_EN = 'Snowy grouper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    c = M.peixe_perca(2.0, 0.5, 0.22, 'marrom_escuro', forma='alto', cauda_tipo='arredondada',
                      cor_nadadeira='marrom_escuro', olho=0.045, iris='vinho', boca_cor='preto',
                      dorsal_perfil=[(.22, 0), (.26, .55), (.4, .62), (.55, .5), (.62, .4), (.84, .42), (.88, 0)])
    # cauda clara (translúcida) por cima
    M.cauda(c, 'arredondada', 0.46, 0.4, 'bege', esp=0.035)
    M.pelvica(c, c.y0 + 0.6, 0.34, 0.3, 'preto')
    # pintas brancas em fileiras
    M.grade_manchas(c, [-0.55 + 0.18 * i for i in range(7)], [-5, 32, 68], (0.018, 0.018, 0.008), 'branco')


L.principal(__file__, construir)
