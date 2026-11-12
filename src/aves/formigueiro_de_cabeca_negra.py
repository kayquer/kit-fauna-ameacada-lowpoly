"""Formigueiro-de-cabeça-negra pousado num galhinho: macho de capuz preto que desce pelo peito e pela barriga, costas e uropígio ruivo-castanhos, asas pretas com pintas brancas e cauda preta com pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Formicivora erythronotos'
NOME = 'Formigueiro-de-cabeça-negra'
NOME_EN = 'Black-hooded antwren'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.115


def corpo(ctx):
    M.mancha_corpo(ctx, 20, 0.0, (0.03, 0.08, 0.012), 'cinza_claro')      # flanco claro


def construir():
    pintas = [(y, z, 0.012, 0.01, 'branco') for y, z in ((-0.07, 0.075), (-0.01, 0.085), (0.05, 0.075),
                                                         (-0.04, 0.035), (0.02, 0.04))]
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_castanho', ventre='preto', peito='preto', cabeca='preto', asa='preto',
                   cauda='preto', bico='preto', pata='grafite'),
        corpo=(0.9, 1.0, 0.95), cabeca=0.115, bico=dict(comp=0.08, r=0.018),
        cauda=dict(forma='graduada', comp=0.4, larg=0.08, queda=24), inclinacao=26, perna=0.1,
        marcas_asa=pintas, marcas_cauda=[(0.035, 0.3, 0.02, 0.03, 'branco')], corpo_extra=corpo)


L.principal(__file__, construir)
