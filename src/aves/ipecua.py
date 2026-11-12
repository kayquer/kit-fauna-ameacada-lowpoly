"""Ipecuá pousado ereto num galho: macho todo cinza-chumbo, um pouco mais claro embaixo, com bico preto forte de ponta em gancho e cauda média caída."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Thamnomanes caesius caesius'
NOME = 'Ipecuá'
NOME_EN = 'Cinereous antshrike'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.145


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_chumbo', ventre='cinza', cabeca='aves_passeriformes_chumbo',
                   asa='grafite', cauda='grafite', bico='preto', pata='grafite'),
        corpo=(0.95, 1.05, 1.0), cabeca=0.115, bico=dict(comp=0.09, r=0.026, gancho=True),
        cauda=dict(forma='reta', comp=0.36, larg=0.09, queda=28), inclinacao=48, perna=0.1)


L.principal(__file__, construir)
