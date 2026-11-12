"""Arapaçu-beija-flor agarrado a um tronco: bico vermelho muito longo e curvo como uma foice, cabeça e peito pardos rajados de creme, costas, asas e cauda ruivas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Campylorhamphus trochilirostris'
NOME = 'Arapaçu-beija-flor'
NOME_EN = 'Red-billed scythebill'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.25


def corpo(ctx):
    M.estrias_corpo(ctx, 'bege', 12, -0.24, 0.0, 200, 330, tam=(0.01, 0.03, 0.008), semente=4)


def cabeca(ctx):
    import random
    rnd = random.Random(2)
    for _ in range(5):
        M.na_cabeca(ctx, rnd.uniform(-10, 45), rnd.uniform(-0.3, 0.5), (0.07, 0.25, 0.2), 'bege')


def construir():
    M.passarinho(
        cores=dict(dorso='ferrugem', ventre='aves_passeriformes_pardo', peito='aves_passeriformes_pardo',
                   cabeca='aves_passeriformes_pardo', asa='ruivo', cauda='ferrugem', bico='aves_passeriformes_bico_rosado',
                   pata='grafite'),
        corpo=(0.85, 1.15, 0.9), cabeca=0.1, bico=dict(comp=0.36, r=0.018, curva=0.5, angulo=68),
        cauda=dict(forma='pontuda', comp=0.34, larg=0.08, queda=22), inclinacao=72, pose='tronco', perna=0.1,
        corpo_extra=corpo, cabeca_extra=cabeca, galho_cor='madeira_escura',
        galho=dict(r=0.06, baixo=-0.5, cima=0.4))


L.principal(__file__, construir)
