"""Veste-amarela pousado num galho: macho com a cabeça, o peito e a barriga amarelo-açafrão, costas, asas e cauda pretas, ombro amarelo e bico preto fino e pontudo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Xanthopsar flavus'
NOME = 'Veste-amarela'
NOME_EN = 'Saffron-cowled blackbird'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.19


def corpo(ctx):
    M.mancha_corpo(ctx, 75, -0.2, (0.05, 0.05, 0.015), 'amarelo_ouro')    # amarelo subindo pelo pescoço


def construir():
    M.passarinho(
        cores=dict(dorso='preto', ventre='amarelo_ouro', peito='amarelo_ouro', cabeca='amarelo_ouro', asa='preto',
                   cauda='preto', bico='preto', pata='preto'),
        corpo=(0.95, 1.1, 0.95), cabeca=0.11, bico=dict(comp=0.13, r=0.022, angulo=-3),
        cauda=dict(forma='graduada', comp=0.36, larg=0.09, queda=22), inclinacao=26, perna=0.13,
        marcas_asa=[(-0.11, 0.08, 0.035, 0.025, 'amarelo_ouro')], corpo_extra=corpo)


L.principal(__file__, construir)
