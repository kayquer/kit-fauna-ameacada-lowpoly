"""Arapaçu-rajado-do-nordeste pousado num galho: pardo com gotas e estrias creme na cabeça, nas costas e no peito, asas e cauda ruivas apoiada no tronco e bico longo e reto."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Xiphorhynchus atlanticus'
NOME = 'Arapaçu-rajado-do-nordeste'
NOME_EN = 'Atlantic woodcreeper'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def corpo(ctx):
    M.estrias_corpo(ctx, 'bege', 9, -0.24, 0.0, 205, 330, tam=(0.012, 0.03, 0.008), semente=21)
    M.estrias_corpo(ctx, 'bege', 5, -0.22, -0.05, 40, 80, tam=(0.01, 0.03, 0.008), semente=22)


def cabeca(ctx):
    rnd = random.Random(3)
    for _ in range(5):
        M.na_cabeca(ctx, rnd.uniform(-10, 70), rnd.uniform(-0.3, 0.5), (0.08, 0.16, 0.2), 'bege')
    M.garganta(ctx, 'bege', larg=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='marrom_medio', ventre='aves_passeriformes_pardo', peito='aves_passeriformes_pardo',
                   cabeca='marrom_medio', asa='ruivo', cauda='ferrugem', bico='grafite', pata='grafite'),
        corpo=(0.85, 1.15, 0.9), cabeca=0.1, bico=dict(comp=0.2, r=0.02, curva=0.05, angulo=-6),
        cauda=dict(forma='pontuda', comp=0.36, larg=0.08, queda=22), inclinacao=40, pose='galho', perna=0.08,
        corpo_extra=corpo, cabeca_extra=cabeca, galho_cor='madeira')


L.principal(__file__, construir)
