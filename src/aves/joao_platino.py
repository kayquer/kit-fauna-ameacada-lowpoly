"""João-platino agarrado a um talo de capim: pardo-amarelado com as costas e o boné rajados de escuro, garganta e barriga creme claras, bico fino e cauda longa e afilada de penas pontudas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Asthenes hudsoni'
NOME = 'João-platino'
NOME_EN = "Hudson's canastero"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.18


def corpo(ctx):
    M.estrias_corpo(ctx, 'marrom_escuro', 9, -0.2, 0.18, 40, 88, tam=(0.01, 0.045, 0.008), semente=11)
    M.estrias_corpo(ctx, 'aves_passeriformes_pardo', 5, -0.2, -0.05, 230, 300, tam=(0.008, 0.03, 0.006), semente=12)


def cabeca(ctx):
    import random
    rnd = random.Random(5)
    for _ in range(4):
        M.na_cabeca(ctx, rnd.uniform(50, 80), rnd.uniform(-0.3, 0.4), (0.07, 0.3, 0.2), 'marrom_escuro')
    M.garganta(ctx, 'branco', larg=0.45)
    M.sobrancelha(ctx, 'creme', ang=30, comp=0.55, larg=0.09)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo_claro', ventre='creme', peito='bege',
                   cabeca='aves_passeriformes_pardo_claro', asa='aves_passeriformes_pardo', cauda='aves_passeriformes_pardo',
                   bico='aves_passeriformes_bico_rosado', pata='pata'),
        corpo=(0.9, 1.0, 0.9), cabeca=0.11, bico=dict(comp=0.075, r=0.018),
        cauda=dict(forma='pontuda', comp=0.55, larg=0.08, queda=18), inclinacao=28, pose='vertical', perna=0.1,
        marcas_cauda=[(0.025, 0.3, 0.008, 0.22, 'marrom_escuro')], corpo_extra=corpo, cabeca_extra=cabeca,
        galho_cor='aves_passeriformes_pardo_claro')


L.principal(__file__, construir)
