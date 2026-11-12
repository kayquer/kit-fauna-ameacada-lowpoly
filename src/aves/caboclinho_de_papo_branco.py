"""Caboclinho-de-papo-branco agarrado a um talo do brejo: macho com boné e costas cinza, papo e peito brancos, barriga e uropígio castanhos, asas pretas com espelho branco e bico cônico escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila palustris'
NOME = 'Caboclinho-de-papo-branco'
NOME_EN = 'Marsh seedeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def corpo(ctx):
    M.mancha_corpo(ctx, 90, 0.17, (0.045, 0.06, 0.012), 'aves_passeriformes_castanho', espelhar=False)   # uropígio


def cabeca(ctx):
    M.garganta(ctx, 'branco', larg=0.6, comp=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_cinza_caboclinho', ventre='aves_passeriformes_castanho', peito='branco',
                   cabeca='aves_passeriformes_cinza_caboclinho', asa='grafite', cauda='grafite', bico='grafite',
                   pata='grafite'),
        corpo=(1.0, 0.95, 1.0), cabeca=0.13, bico=dict(comp=0.075, r=0.04, angulo=-8),
        cauda=dict(comp=0.24, queda=20), inclinacao=40, pose='vertical', perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')], corpo_extra=corpo, cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro')


L.principal(__file__, construir)
