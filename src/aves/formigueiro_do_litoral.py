"""Formigueiro-do-litoral pousado num galhinho da restinga: macho de face, garganta, peito e barriga pretos sem faixa branca, costas pardo-acinzentadas, pintas brancas na asa preta e cauda longa preta de pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Formicivora littoralis'
NOME = 'Formigueiro-do-litoral'
NOME_EN = 'Restinga antwren'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.na_cabeca(ctx, -15, -0.1, (0.45, 0.7, 0.22), 'preto')
    M.garganta(ctx, 'preto', larg=0.55, comp=0.5, desce=0.4)


def construir():
    pintas = [(y, z, 0.012, 0.01, 'branco') for y, z in ((-0.07, 0.07), (-0.01, 0.08), (0.05, 0.07),
                                                         (-0.04, 0.03), (0.02, 0.035))]
    M.passarinho(
        cores=dict(dorso='grafite', ventre='preto', peito='preto', cabeca='grafite', asa='preto', cauda='preto',
                   bico='preto', pata='grafite'),
        corpo=(0.9, 1.0, 0.95), cabeca=0.115, bico=dict(comp=0.085, r=0.018),
        cauda=dict(forma='graduada', comp=0.42, larg=0.08, queda=24), inclinacao=26, perna=0.1,
        marcas_asa=pintas, marcas_cauda=[(0.035, 0.32, 0.02, 0.03, 'branco')], cabeca_extra=cabeca,
        galho_cor='madeira_escura')


L.principal(__file__, construir)
