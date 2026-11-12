"""Sabiá-castanho pousado num galho: sabiá todo castanho-ruivo, com a garganta laranja-viva, a barriga um pouco mais clara e o bico escuro de mandíbula amarela."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Cichlopsis leucogenys'
NOME = 'Sabiá-castanho'
NOME_EN = 'Rufous-brown solitaire'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.21


def cabeca(ctx):
    M.garganta(ctx, 'laranja_vivo', larg=0.5, comp=0.5, desce=0.3)
    b = ctx['bico']   # mandíbula amarela por baixo
    L.cano((b[0][0], b[0][1], b[0][2] - 0.012), (b[2][0], b[2][1], b[2][2] - 0.006), 0.011, 'bico_amarelo', lados=3)


def construir():
    M.passarinho(
        cores=dict(dorso='castanho', ventre='caramelo', peito='ruivo', cabeca='castanho', asa='marrom_medio',
                   cauda='marrom_medio', bico='grafite', pata='pata'),
        corpo=(1.0, 1.1, 1.0), cabeca=0.115, bico=dict(comp=0.075, r=0.022),
        cauda=dict(forma='reta', comp=0.38, larg=0.1, queda=18), inclinacao=24, perna=0.12,
        cabeca_extra=cabeca)


L.principal(__file__, construir)
