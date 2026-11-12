"""Anambezinho pousado no alto de um galho: passarinho miúdo e atarracado, cinza em cima, garganta e face cor de camurça, peito e barriga brancos barrados de cinza, tufo roxo no lado do peito, bico curtíssimo e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Iodopleura pipra'
NOME = 'Anambezinho'
NOME_EN = 'Buff-throated purpletuft'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.095


def corpo(ctx):
    for i, y in enumerate((-0.16, -0.1, -0.04, 0.02, 0.08)):
        for ang in (225, 270, 315):
            M.mancha_corpo(ctx, ang, y, (0.05, 0.008, 0.006), 'cinza', espelhar=False)   # barrado
    M.mancha_corpo(ctx, 15, -0.12, (0.04, 0.05, 0.02), 'roxo')         # tufo roxo do macho
    M.mancha_corpo(ctx, 10, 0.08, (0.03, 0.05, 0.015), 'branco')       # tufo branco do flanco


def cabeca(ctx):
    M.garganta(ctx, 'bege', larg=0.6, comp=0.5)
    M.na_cabeca(ctx, -25, -0.1, (0.3, 0.45, 0.2), 'bege')


def construir():
    M.passarinho(
        cores=dict(dorso='cinza', ventre='branco', cabeca='cinza', asa='grafite', cauda='grafite', bico='preto',
                   pata='grafite'),
        corpo=(1.1, 0.9, 1.05), cabeca=0.125, bico=dict(comp=0.045, r=0.026),
        cauda=dict(forma='reta', comp=0.16, larg=0.09, queda=15), inclinacao=22, perna=0.07,
        asa=dict(comp=1.6), corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
