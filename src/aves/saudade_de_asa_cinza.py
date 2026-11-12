"""Saudade-de-asa-cinza pousada num galho: cotinga grande e robusta verde-oliva amarelada, mais amarela na barriga, com as asas e a cauda cinzentas e bico curto e largo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Lipaugus conditus'
NOME = 'Saudade-de-asa-cinza'
NOME_EN = 'Grey-winged cotinga'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva_amarelo', ventre='amarelo_claro', peito='aves_passeriformes_oliva_amarelo',
                   cabeca='aves_passeriformes_oliva_amarelo', asa='cinza', cauda='cinza', bico='grafite', pata='grafite'),
        corpo=(1.1, 1.1, 1.05), cabeca=0.115, bico=dict(comp=0.07, r=0.026, achatado=1.3),
        cauda=dict(forma='reta', comp=0.4, larg=0.11, queda=25), inclinacao=30, perna=0.1,
        asa=dict(comp=1.2, alt=1.1), marcas_asa=[(0.12, 0.05, 0.12, 0.012, 'cinza_claro')])


L.principal(__file__, construir)
