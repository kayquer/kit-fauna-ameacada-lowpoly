"""Tico-tico-de-máscara-negra agarrado a um talo de capim: macho de cabeça preta com uma sobrancelha branca longa, garganta e barriga brancas, costas oliva-pardas rajadas, bico amarelo de cúlmen escuro e cauda com pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Coryphaspiza melanotis'
NOME = 'Tico-tico-de-máscara-negra'
NOME_EN = 'Black-masked finch'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def corpo(ctx):
    M.estrias_corpo(ctx, 'marrom_escuro', 8, -0.12, 0.15, 55, 85, tam=(0.01, 0.04, 0.008), semente=8)


def cabeca(ctx):
    M.sobrancelha(ctx, 'branco', ang=30, dy=0.1, comp=0.65, larg=0.1)
    M.garganta(ctx, 'branco', larg=0.45, comp=0.4)
    b = ctx['bico']   # cúlmen escuro sobre o bico amarelo
    L.cano(b[0], b[2], 0.012, 'preto', lados=3)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva', ventre='branco', peito='branco', cabeca='preto',
                   asa='aves_passeriformes_oliva_amarelo', cauda='marrom_escuro', bico='bico_amarelo', pata='pata'),
        corpo=(0.95, 1.0, 0.95), cabeca=0.12, bico=dict(comp=0.085, r=0.032),
        cauda=dict(forma='graduada', comp=0.3, larg=0.08, queda=18), inclinacao=30, pose='vertical', perna=0.1,
        marcas_cauda=[(0.04, 0.24, 0.02, 0.025, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro')


L.principal(__file__, construir)
