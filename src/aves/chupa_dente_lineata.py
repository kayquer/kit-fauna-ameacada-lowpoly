"""Chupa-dente pousado baixo num galhinho: passarinho redondo de pernas longas, garganta e peito ruivo-alaranjados, boné pardo-oliva, faixa cinza atrás do olho, barriga branca e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Conopophaga lineata lineata'
NOME = 'Chupa-dente'
NOME_EN = 'Rufous gnateater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.garganta(ctx, 'ruivo', larg=0.6, comp=0.5, desce=0.4)
    M.na_cabeca(ctx, -20, 0.0, (0.35, 0.6, 0.22), 'ruivo')               # face ruiva
    M.sobrancelha(ctx, 'cinza_claro', ang=22, dy=0.25, comp=0.55, larg=0.14)   # tufo cinza pós-ocular


def construir():
    M.passarinho(
        cores=dict(dorso='marrom_medio', ventre='branco', peito='ruivo', cabeca='aves_passeriformes_oliva',
                   asa='marrom_medio', cauda='marrom_medio', bico='grafite', pata='cinza_claro'),
        corpo=(1.1, 0.9, 1.1), cabeca=0.125, bico=dict(comp=0.07, r=0.022),
        cauda=dict(forma='reta', comp=0.16, larg=0.08, queda=25), inclinacao=28, perna=0.17, cabeca_extra=cabeca)


L.principal(__file__, construir)
