"""Bicudinho-do-brejo agarrado a um talo de capim do brejo: macho pardo-acinzentado em cima, face, garganta e peito pretos contornados por uma faixa branca, pintas brancas na asa, bico fino e pontudo e cauda longa com pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Formicivora acutirostris'
NOME = 'Bicudinho-do-brejo'
NOME_EN = 'Marsh antwren'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.14


def corpo(ctx):
    for y in (-0.2, -0.1, 0.0, 0.1):
        M.mancha_corpo(ctx, 20, y, (0.02, 0.06, 0.01), 'branco')     # faixa branca do flanco


def cabeca(ctx):
    M.na_cabeca(ctx, -20, -0.1, (0.4, 0.65, 0.22), 'preto')        # face preta
    M.garganta(ctx, 'preto', larg=0.55, comp=0.5, desce=0.4)
    M.sobrancelha(ctx, 'branco', ang=28, dy=0.0, comp=0.75, larg=0.1)


def construir():
    M.passarinho(
        cores=dict(dorso='marrom_medio', ventre='grafite', peito='preto', cabeca='marrom_medio', asa='grafite',
                   cauda='preto', bico='preto', pata='grafite'),
        corpo=(0.85, 1.0, 0.9), cabeca=0.11, bico=dict(comp=0.11, r=0.016),
        cauda=dict(forma='graduada', comp=0.48, larg=0.08, queda=15), inclinacao=30, pose='vertical', perna=0.1,
        marcas_asa=[(-0.06, 0.06, 0.012, 0.01, 'branco'), (0.0, 0.07, 0.012, 0.01, 'branco'),
                    (0.06, 0.06, 0.012, 0.01, 'branco'), (-0.03, 0.02, 0.012, 0.01, 'branco'),
                    (0.03, 0.025, 0.012, 0.01, 'branco')],
        marcas_cauda=[(0, 0.44, 0.05, 0.035, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro', galho=dict(angulo=30))


L.principal(__file__, construir)
