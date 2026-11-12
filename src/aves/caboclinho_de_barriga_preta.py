"""Caboclinho-de-barriga-preta pousado num galhinho: macho cinza-azulado com garganta, peito e uma larga faixa no meio da barriga pretos, asas escuras com espelho branco e bico cônico preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila melanogaster'
NOME = 'Caboclinho-de-barriga-preta'
NOME_EN = 'Black-bellied seedeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.105


def corpo(ctx):
    for y in (-0.08, 0.04, 0.13):   # a faixa preta continua pela barriga até perto da cauda
        M.mancha_corpo(ctx, 270, y, (0.07, 0.07, 0.02), 'preto', espelhar=False)


def cabeca(ctx):
    M.garganta(ctx, 'preto', larg=0.6, comp=0.55, desce=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='cinza_azulado', ventre='cinza', peito='preto', cabeca='cinza_azulado', asa='grafite',
                   cauda='grafite', bico='preto', pata='grafite'),
        corpo=(1.0, 0.95, 1.0), cabeca=0.13, bico=dict(comp=0.075, r=0.04, angulo=-8),
        cauda=dict(comp=0.24, queda=20), inclinacao=30, perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
