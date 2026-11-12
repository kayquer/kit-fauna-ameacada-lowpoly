"""Sapinho-admirável-da-barriga-vermelha sentado: corpo verde-vivo salpicado de pintas amarelas, pele granulosa e mãos, pés e barriga vermelhos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Melanophryniscus admirabilis'
NOME = 'Sapinho-admirável-da-barriga-vermelha'
NOME_EN = 'Admirable redbelly toad'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.04


def construir():
    A = M.sapo('anfibios_verde_vivo', 'anfibios_vermelho', maos='anfibios_vermelho', larg=1.05, alt=1.1,
               cab=0.9, pernas=0.9, postura=0.15, olho=0.85, iris='olho')
    M.pintas(A, 22, 'anfibios_amarelo_pinta', semente=4, tam=(0.028, 0.03))
    M.granulos(A, 10, 'anfibios_verde_oliva', semente=9, tam=0.016)
    # pintas amarelas também nas coxas
    for sx in (1, -1):
        j = A['joelho']
        L.mancha((sx * (j[0] - 0.04), j[1] + 0.12, j[2] + 0.06), (0.022, 0.022, 0.01), 'anfibios_amarelo_pinta')


L.principal(__file__, construir)
