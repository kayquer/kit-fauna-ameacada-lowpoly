"""Rabo-amarelo pousado num cipó: pardo-oliva escuro com estrias creme na cabeça, nas costas e no peito, garganta laranja-ferrugem e cauda longa, larga e ruiva."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Thripophaga macroura'
NOME = 'Rabo-amarelo'
NOME_EN = 'Striated softtail'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.18


def corpo(ctx):
    M.estrias_corpo(ctx, 'bege', 8, -0.2, 0.12, 45, 85, tam=(0.008, 0.04, 0.007), semente=13)
    M.estrias_corpo(ctx, 'bege', 6, -0.22, 0.0, 215, 320, tam=(0.008, 0.03, 0.007), semente=14)


def cabeca(ctx):
    M.garganta(ctx, 'laranja_vivo', larg=0.5, comp=0.45)
    import random
    rnd = random.Random(6)
    for _ in range(4):
        M.na_cabeca(ctx, rnd.uniform(20, 75), rnd.uniform(-0.3, 0.4), (0.06, 0.28, 0.2), 'bege')


def construir():
    M.passarinho(
        cores=dict(dorso='marrom_escuro', ventre='aves_passeriformes_pardo', peito='marrom_medio',
                   cabeca='marrom_escuro', asa='castanho', cauda='ruivo', bico='aves_passeriformes_bico_cinza',
                   pata='grafite'),
        corpo=(0.95, 1.05, 0.95), cabeca=0.11, bico=dict(comp=0.08, r=0.02),
        cauda=dict(forma='graduada', comp=0.55, larg=0.11, queda=28), inclinacao=30, perna=0.11,
        corpo_extra=corpo, cabeca_extra=cabeca, galho_cor='verde_musgo')


L.principal(__file__, construir)
