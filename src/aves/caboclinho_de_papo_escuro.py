"""Caboclinho-de-papo-escuro pousado num galhinho: macho com boné e costas cinza, papo preto bem marcado, peito e barriga castanho-canela, asas escuras com espelho branco e bico cônico escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila ruficollis'
NOME = 'Caboclinho-de-papo-escuro'
NOME_EN = 'Dark-throated seedeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def corpo(ctx):
    M.babador(ctx, 'preto', larg=0.085, alt=0.09, z=0.0)


def cabeca(ctx):
    M.garganta(ctx, 'preto', larg=0.62, comp=0.55, desce=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_cinza_caboclinho', ventre='aves_passeriformes_canela',
                   peito='ferrugem', cabeca='aves_passeriformes_cinza_caboclinho', asa='grafite', cauda='grafite',
                   bico='grafite', pata='grafite'),
        corpo=(1.0, 0.95, 1.0), cabeca=0.13, bico=dict(comp=0.075, r=0.04, angulo=-8),
        cauda=dict(comp=0.24, queda=20), inclinacao=32, perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
