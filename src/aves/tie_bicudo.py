"""Tiê-bicudo pousado num galho: macho preto lustroso de barriga branca, pequeno espelho branco na asa e bico cônico grosso cinza-azulado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Conothraupis mesoleuca'
NOME = 'Tiê-bicudo'
NOME_EN = 'Cone-billed tanager'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.16


def construir():
    M.passarinho(
        cores=dict(dorso='preto', ventre='branco', cabeca='preto', asa='preto', cauda='preto',
                   bico='aves_passeriformes_bico_cinza', pata='grafite'),
        corpo=(1.0, 1.0, 1.05), cabeca=0.125, bico=dict(comp=0.09, r=0.045, angulo=-8),
        cauda=dict(forma='reta', comp=0.36, larg=0.1, queda=28), inclinacao=36, perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')])


L.principal(__file__, construir)
