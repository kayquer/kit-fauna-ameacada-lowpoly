"""Pintor-verdadeiro pousado num galho: saíra de cabeça verde-turquesa com máscara e garganta pretas, costas pretas, uropígio laranja vivo, asas e cauda azuis com bordas turquesa e peito azul-violeta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Tangara fastuosa'
NOME = 'Pintor-verdadeiro'
NOME_EN = 'Seven-colored tanager'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.135


def corpo(ctx):
    M.mancha_corpo(ctx, 90, 0.13, (0.06, 0.07, 0.015), 'laranja_vivo', espelhar=False)    # uropígio laranja
    M.mancha_corpo(ctx, 45, 0.12, (0.04, 0.06, 0.014), 'laranja_vivo')


def cabeca(ctx):
    M.mascara(ctx, 'preto', alt=0.3, comp=0.45, dy=-0.35, ang=-5)
    M.garganta(ctx, 'preto', larg=0.5, comp=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='preto', ventre='aves_passeriformes_azul_violeta', peito='azul_cobalto',
                   cabeca='aves_passeriformes_turquesa', asa='azul', cauda='azul_escuro', bico='preto', pata='grafite'),
        corpo=(1.0, 1.0, 1.0), cabeca=0.125, bico=dict(comp=0.07, r=0.028),
        cauda=dict(forma='reta', comp=0.28, larg=0.09, queda=18), inclinacao=24, perna=0.11,
        marcas_asa=[(-0.1, 0.08, 0.04, 0.025, 'aves_passeriformes_turquesa'), (0.12, 0.05, 0.1, 0.012, 'preto')],
        corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
