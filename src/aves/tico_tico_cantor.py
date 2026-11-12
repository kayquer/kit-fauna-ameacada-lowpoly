"""Tico-tico-cantor pousado num galhinho: cabeça cinza com listras pretas no alto e no olho, costas verde-oliva, encontro amarelo na asa e barriga cinza-esbranquiçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Arremonops conirostris'
NOME = 'Tico-tico-cantor'
NOME_EN = 'Black-striped sparrow'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.16


def cabeca(ctx):
    M.coroa(ctx, 'preto', comp=0.8, larg=0.55)               # listras laterais pretas da coroa...
    M.coroa(ctx, 'cinza', comp=0.8, larg=0.26, alto=1.22)   # ...separadas pela faixa cinza do meio
    M.mascara(ctx, 'preto', alt=0.16, comp=0.65, dy=-0.05, ang=16)
    M.garganta(ctx, 'cinza_claro')


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva_amarelo', ventre='cinza_claro', peito='cinza', cabeca='cinza',
                   asa='aves_passeriformes_oliva', cauda='aves_passeriformes_oliva', bico='grafite', pata='pata'),
        corpo=(1.0, 1.05, 1.0), bico=dict(comp=0.085, r=0.03), cauda=dict(forma='graduada', comp=0.32, queda=15),
        inclinacao=18, perna=0.13, marcas_asa=[(-0.11, 0.08, 0.04, 0.025, 'amarelo_ouro')], cabeca_extra=cabeca)


L.principal(__file__, construir)
