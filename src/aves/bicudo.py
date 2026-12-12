"""Bicudo macho pousado num galho: passarinho robusto todo preto-lustroso, com o bico cônico enorme cor de marfim e um espelho branco pequeno na asa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila maximiliani'
NOME = 'Bicudo'
NOME_EN = 'Great-billed seed finch'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.16


def corpo(ctx):
    # axilas brancas aparecendo sob a asa
    M.mancha_corpo(ctx, -10, -0.1, (0.025, 0.05, 0.012), 'branco')


def construir():
    M.passarinho(
        cores=dict(dorso='preto', ventre='preto', cabeca='preto', asa='preto', cauda='preto',
                   bico='aves_passeriformes_bico_marfim', pata='grafite'),
        corpo=(1.1, 1.0, 1.08), cabeca=0.13, esc_cabeca=(0.95, 1.0, 0.98),
        bico=dict(comp=0.095, r=0.058, angulo=-8),
        cauda=dict(forma='reta', comp=0.3, larg=0.1, queda=14), inclinacao=26, perna=0.1,
        marcas_asa=[(-0.06, 0.045, 0.028, 0.022, 'branco')], corpo_extra=corpo)


L.principal(__file__, construir)
