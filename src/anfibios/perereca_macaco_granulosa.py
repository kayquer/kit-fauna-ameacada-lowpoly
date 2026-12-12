"""Perereca-macaco-granulosa empoleirada: perereca esguia de dorso verde-vivo salpicado de grânulos brancos, coxas, mãos e pés laranja (cores escondidas quando ela dobra as pernas), flanco laranja, olhos grandes de pupila vertical e membros longos e finos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402,F401
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Agalychnis granulosa'
NOME = 'Perereca-macaco-granulosa'
NOME_EN = 'Granular leaf frog'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.045


def construir():
    A = M.sapo('anfibios_verde_vivo', 'anfibios_creme_amarelado', membros='anfibios_verde_vivo',
               coxa='anfibios_abobora', maos='anfibios_abobora', larg=0.82, alt=0.95, cab=1.0, focinho=-0.03,
               pernas=1.3, bracos=1.35, grossura=0.8, postura=0.9, olho=1.15, discos='anfibios_abobora',
               r_disco=0.026)
    M.faixa(A, 2, -0.26, 0.3, 'anfibios_abobora', larg=0.05)          # flanco laranja
    M.faixa(A, 22, -0.3, 0.32, 'branco', larg=0.014, espessura=0.008)  # linha clara entre dorso e flanco
    M.granulos(A, 16, 'branco', semente=7, tam=0.014, ang=(40, 140))


L.principal(__file__, construir)
