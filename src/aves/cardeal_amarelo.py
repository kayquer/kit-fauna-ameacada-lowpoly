"""Cardeal-amarelo pousado num galho: macho amarelo-oliva de topete preto pontudo e garganta preta, sobrancelha e bigode amarelos, costas oliva rajadas de preto e bico cônico cinza."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Gubernatrix cristata'
NOME = 'Cardeal-amarelo'
NOME_EN = 'Yellow cardinal'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.2


def corpo(ctx):
    M.estrias_corpo(ctx, 'preto', 8, -0.12, 0.15, 55, 85, tam=(0.01, 0.04, 0.008), semente=2)


def cabeca(ctx):
    M.coroa(ctx, 'preto', comp=0.7, larg=0.45)
    M.crista(ctx, 'preto', comp=0.6, alt=1.2, larg=0.22, para_tras=0.45)
    M.garganta(ctx, 'preto', larg=0.42, comp=0.45, desce=0.3)
    M.sobrancelha(ctx, 'amarelo_ouro', ang=38, dy=0.05, comp=0.65, larg=0.13)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva_amarelo', ventre='amarelo_ouro', peito='amarelo_ouro',
                   cabeca='amarelo_ouro', asa='verde_oliva', cauda='amarelo_ouro', bico='aves_passeriformes_bico_cinza',
                   pata='grafite'),
        corpo=(1.0, 1.05, 1.0), cabeca=0.12, bico=dict(comp=0.085, r=0.036),
        cauda=dict(forma='reta', comp=0.34, larg=0.1, queda=12), inclinacao=24, perna=0.12,
        marcas_asa=[(0.05, 0.06, 0.12, 0.012, 'preto'), (0.12, 0.02, 0.1, 0.012, 'preto')],
        marcas_cauda=[(0, 0.18, 0.025, 0.16, 'grafite')], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
