"""Crejoá macho pousado num galho: cotinga rechonchuda azul-cobalto brilhante, garganta e uma cinta no peito roxas, asas e cauda pretas com bordas azuis, cabeça pequena e bico curto preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Cotinga maculata'
NOME = 'Crejoá'
NOME_EN = 'Banded cotinga'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.2

AZUL = 'aves_passeriformes_azul_crejoa'
ROXO = 'aves_passeriformes_roxo_crejoa'


def corpo(ctx):
    # cinta roxa atravessando o peito e roxo da barriga
    for a in (-60, -25):
        M.mancha_corpo(ctx, a, -0.12, (0.05, 0.045, 0.018), ROXO)
    M.mancha_corpo(ctx, -90, -0.12, (0.07, 0.05, 0.018), ROXO, espelhar=False)
    M.mancha_corpo(ctx, -90, 0.02, (0.06, 0.06, 0.018), ROXO, espelhar=False)
    # manchas pretas salpicadas nas costas (a "maculata")
    for y, a in ((-0.12, 70), (-0.03, 80), (0.06, 65)):
        M.mancha_corpo(ctx, a, y, (0.018, 0.022, 0.01), 'preto')


def cabeca(ctx):
    M.garganta(ctx, ROXO, larg=0.55, comp=0.45, alt=0.32, desce=0.4)


def construir():
    M.passarinho(
        cores=dict(dorso=AZUL, ventre=AZUL, cabeca=AZUL, asa='preto', cauda='preto', bico='preto', pata='grafite'),
        corpo=(1.18, 1.05, 1.15), cabeca=0.11, bico=dict(comp=0.05, r=0.024),
        cauda=dict(forma='reta', comp=0.27, larg=0.1, queda=18), inclinacao=26, perna=0.09,
        asa=dict(comp=1.1, alt=1.0),
        marcas_asa=[(-0.12, 0.07, 0.035, 0.035, AZUL), (0.02, 0.06, 0.07, 0.012, AZUL), (0.12, 0.04, 0.06, 0.01, AZUL)],
        marcas_cauda=[(0.035, 0.05, 0.01, 0.05, AZUL)], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
