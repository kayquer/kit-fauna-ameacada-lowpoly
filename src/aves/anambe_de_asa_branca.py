"""Anambé-de-asa-branca pousado no alto de um galho: macho todo púrpura-escuro quase preto, com as asas inteiras brancas, olho claro e bico curto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Xipholena atropurpurea'
NOME = 'Anambé-de-asa-branca'
NOME_EN = 'White-winged cotinga'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.19


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_purpura', ventre='aves_passeriformes_purpura', cabeca='aves_passeriformes_purpura',
                   asa='branco', cauda='aves_passeriformes_purpura', bico='aves_passeriformes_bico_cinza', pata='grafite'),
        corpo=(1.1, 1.05, 1.05), cabeca=0.115, bico=dict(comp=0.055, r=0.026),
        cauda=dict(forma='reta', comp=0.24, larg=0.1, queda=18), inclinacao=24, perna=0.09,
        asa=dict(comp=1.3, alt=1.15), marcas_asa=[(-0.12, 0.08, 0.035, 0.03, 'aves_passeriformes_purpura')],
        cor_olho='aves_passeriformes_olho_claro')


L.principal(__file__, construir)
