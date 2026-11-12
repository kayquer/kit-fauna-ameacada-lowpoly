"""Formigueiro-de-cauda-ruiva pousado baixo num galho caído: macho pardo de face e garganta pretas, peito preto escamado de branco, barriga creme, pintas claras na asa e cauda ruiva."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Myrmoderus ruficauda'
NOME = 'Formigueiro-de-cauda-ruiva'
NOME_EN = 'Scalloped antbird'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def corpo(ctx):
    rnd = random.Random(41)
    for _ in range(9):   # escamas brancas no peito preto
        pos, rot = M.superficie(ctx, rnd.uniform(220, 320), rnd.uniform(-0.24, -0.04))
        L.mancha(pos, (0.02, 0.012, 0.007), 'branco', rot=rot)


def cabeca(ctx):
    M.na_cabeca(ctx, -20, -0.15, (0.42, 0.6, 0.22), 'preto')
    M.garganta(ctx, 'preto', larg=0.55, comp=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='marrom_medio', ventre='bege', peito='preto', cabeca='marrom_medio', asa='marrom_escuro',
                   cauda='ferrugem', bico='preto', pata='pele_rosa'),
        corpo=(1.0, 1.0, 1.0), cabeca=0.12, bico=dict(comp=0.085, r=0.02),
        cauda=dict(forma='reta', comp=0.28, larg=0.09, queda=10), inclinacao=14, perna=0.12,
        marcas_asa=[(-0.06, 0.07, 0.012, 0.01, 'bege'), (0.0, 0.08, 0.012, 0.01, 'bege'),
                    (-0.03, 0.03, 0.012, 0.01, 'bege')],
        corpo_extra=corpo, cabeca_extra=cabeca, galho_cor='madeira_escura', galho=dict(meio=0.3))


L.principal(__file__, construir)
