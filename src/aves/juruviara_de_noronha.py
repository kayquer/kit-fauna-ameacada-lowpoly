"""Juruviara-de-noronha pousada num galho: costas verde-oliva, boné acinzentado, sobrancelha clara apagada, garganta e barriga esbranquiçadas com flancos amarelados e bico fino e comprido."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Vireo gracilirostris'
NOME = 'Juruviara-de-noronha'
NOME_EN = 'Noronha vireo'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.13


def corpo(ctx):
    M.mancha_corpo(ctx, 340, -0.02, (0.05, 0.1, 0.014), 'amarelo_claro')     # flancos amarelados


def cabeca(ctx):
    M.coroa(ctx, 'cinza', comp=0.8, larg=0.55)
    M.sobrancelha(ctx, 'cinza_claro', ang=32, dy=0.0, comp=0.65, larg=0.09)
    M.garganta(ctx, 'branco', larg=0.5, comp=0.42)


def construir():
    M.passarinho(
        cores=dict(dorso='verde_oliva', ventre='creme', peito='branco', cabeca='verde_oliva', asa='verde_musgo',
                   cauda='verde_musgo', bico='aves_passeriformes_bico_cinza', pata='cinza_azulado'),
        corpo=(0.95, 1.0, 0.95), cabeca=0.12, bico=dict(comp=0.1, r=0.018),
        cauda=dict(forma='reta', comp=0.3, larg=0.08, queda=15), inclinacao=22, perna=0.1,
        corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
