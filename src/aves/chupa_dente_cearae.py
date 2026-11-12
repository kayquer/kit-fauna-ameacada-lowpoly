"""Chupa-dente do Nordeste pousado baixo num galhinho: passarinho redondo de pernas longas com a cabeça inteira, a garganta e o peito ruivo-alaranjados, tufo branco atrás do olho, costas pardas e barriga branca."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Conopophaga cearae'
NOME = 'Chupa-dente'
NOME_EN = 'Ceara gnateater'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.garganta(ctx, 'laranja_vivo', larg=0.6, comp=0.5, desce=0.4)
    M.sobrancelha(ctx, 'branco', ang=20, dy=0.3, comp=0.5, larg=0.16)    # tufo branco pós-ocular


def construir():
    M.passarinho(
        cores=dict(dorso='castanho', ventre='branco', peito='laranja_vivo', cabeca='ruivo', asa='marrom_medio',
                   cauda='marrom_medio', bico='grafite', pata='cinza_claro'),
        corpo=(1.1, 0.9, 1.1), cabeca=0.125, bico=dict(comp=0.07, r=0.022),
        cauda=dict(forma='reta', comp=0.16, larg=0.08, queda=25), inclinacao=28, perna=0.17, cabeca_extra=cabeca)


L.principal(__file__, construir)
