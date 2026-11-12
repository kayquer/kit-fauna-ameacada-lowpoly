"""Pixoxó pousado num bambu: macho pardo-oliva de garganta branca, risco branco atrás do olho, duas faixas claras na asa, barriga ocre e bico cônico grosso amarelado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila frontalis'
NOME = 'Pixoxó'
NOME_EN = 'Buffy-fronted seedeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.garganta(ctx, 'branco', larg=0.5, comp=0.42)
    M.sobrancelha(ctx, 'branco', ang=25, dy=0.3, comp=0.35, larg=0.09)
    M.na_cabeca(ctx, 90, -0.55, (0.3, 0.22, 0.2), 'bege', espelhar=False)           # testa clara


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva', ventre='aves_passeriformes_ocre', peito='verde_oliva',
                   cabeca='aves_passeriformes_oliva', asa='marrom_medio', cauda='marrom_medio',
                   bico='bico_claro', pata='grafite'),
        corpo=(1.0, 1.0, 1.0), cabeca=0.13, bico=dict(comp=0.085, r=0.045, angulo=-10),
        cauda=dict(comp=0.28, queda=18), inclinacao=28, perna=0.1,
        marcas_asa=[(-0.02, 0.07, 0.07, 0.012, 'bege'), (0.06, 0.03, 0.07, 0.012, 'bege')],
        cabeca_extra=cabeca, galho_cor='verde_oliva')


L.principal(__file__, construir)
