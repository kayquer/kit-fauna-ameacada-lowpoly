"""Saíra-apunhalada pousada num galho: costas cinza, máscara preta, peito e barriga brancos e uma mancha vermelho-cereja na garganta, como um golpe de punhal, com asas e cauda pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Nemosia rourei'
NOME = 'Saíra-apunhalada'
NOME_EN = 'Cherry-throated tanager'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.14


def cabeca(ctx):
    M.mascara(ctx, 'preto', alt=0.42, comp=0.75, dy=-0.15, ang=0)
    M.na_cabeca(ctx, 75, -0.55, (0.18, 0.2, 0.2), 'preto')       # testa preta ligando a máscara
    M.garganta(ctx, 'carmim', larg=0.55, comp=0.5, desce=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='cinza', ventre='branco', peito='branco', cabeca='cinza_claro', asa='preto', cauda='preto',
                   bico='preto', pata='grafite'),
        corpo=(0.95, 1.0, 1.0), cabeca=0.12, bico=dict(comp=0.07, r=0.024),
        cauda=dict(forma='reta', comp=0.3, larg=0.09, queda=16), inclinacao=24, perna=0.1, cabeca_extra=cabeca,
        cor_olho='aves_passeriformes_olho_claro')


L.principal(__file__, construir)
