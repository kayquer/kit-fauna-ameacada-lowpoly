"""Caboclinho-de-barriga-vermelha agarrado a um talo de capim: macho com boné, nuca e costas cinza, a face, a garganta e toda a parte de baixo canela-avermelhada, asas escuras com espelho branco e bico cônico escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila hypoxantha'
NOME = 'Caboclinho-de-barriga-vermelha'
NOME_EN = 'Tawny-bellied seedeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def cabeca(ctx):
    M.garganta(ctx, 'aves_passeriformes_canela', larg=0.62, comp=0.55, desce=0.3)
    M.na_cabeca(ctx, -25, -0.05, (0.38, 0.55, 0.22), 'aves_passeriformes_canela')   # face canela


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_cinza_caboclinho', ventre='aves_passeriformes_canela',
                   peito='aves_passeriformes_canela', cabeca='aves_passeriformes_cinza_caboclinho', asa='grafite',
                   cauda='grafite', bico='grafite', pata='grafite'),
        corpo=(1.0, 0.95, 1.0), cabeca=0.13, bico=dict(comp=0.075, r=0.04, angulo=-8),
        cauda=dict(comp=0.24, queda=20), inclinacao=38, pose='vertical', perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')], cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro')


L.principal(__file__, construir)
