"""Galito pousado num talo de capim: macho preto e branco, de face e barriga brancas, costas pretas, faixa branca na asa, meia gola preta no peito e a cauda de penas largas erguida em pé como a de um galo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Alectrurus tricolor'
NOME = 'Galito'
NOME_EN = 'Cock-tailed tyrant'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.19


def corpo(ctx):
    # cauda de galo: duas penas largas em pé, levemente abertas
    for s in (1, -1):
        L.lamina([(0.0, 0.0), (0.05, -0.01), (0.15, 0.17), (0.12, 0.33), (0.05, 0.3), (0.02, 0.12)], 0.012, 'preto',
                 pos=(s * 0.022, 0.17, 0.05), rot=(0, s * 8, 0))
    M.mancha_corpo(ctx, 25, -0.17, (0.05, 0.045, 0.014), 'preto')     # meia gola preta nos lados do peito


def cabeca(ctx):
    M.coroa(ctx, 'preto', comp=0.8, larg=0.5, dy=0.15)
    M.na_cabeca(ctx, 55, 0.35, (0.3, 0.45, 0.2), 'preto')


def construir():
    M.passarinho(
        cores=dict(dorso='preto', ventre='branco', peito='branco', cabeca='branco', asa='preto', cauda='preto',
                   bico='bico_amarelo', pata='grafite'),
        corpo=(0.9, 1.0, 0.95), cabeca=0.11, bico=dict(comp=0.06, r=0.02),
        cauda=dict(forma=None), inclinacao=20, pose='vertical', perna=0.1,
        marcas_asa=[(-0.06, 0.07, 0.1, 0.025, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro')


L.principal(__file__, construir)
