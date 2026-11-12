"""Cantador-ocráceo pousado num galhinho: boné preto rajado de branco, sobrancelha branca, garganta e peito brancos estriados de preto, flancos ocráceos, costas pardas, asas pretas com pintas brancas e uropígio ruivo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Hypocnemis ochrogyna'
NOME = 'Cantador-ocráceo'
NOME_EN = 'Rondonia warbling antbird'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.115


def corpo(ctx):
    M.estrias_corpo(ctx, 'preto', 7, -0.24, -0.08, 230, 300, tam=(0.008, 0.03, 0.007), semente=31)
    M.mancha_corpo(ctx, 345, 0.02, (0.06, 0.1, 0.015), 'aves_passeriformes_ocre')   # flancos ocráceos
    M.mancha_corpo(ctx, 90, 0.17, (0.04, 0.05, 0.012), 'ruivo', espelhar=False)      # uropígio


def cabeca(ctx):
    M.coroa(ctx, 'preto', comp=0.85, larg=0.55, dy=0.05)
    M.sobrancelha(ctx, 'branco', ang=35, dy=0.05, comp=0.7, larg=0.1)
    M.garganta(ctx, 'branco', larg=0.5, comp=0.45)


def construir():
    pintas = [(y, z, 0.011, 0.01, 'branco') for y, z in ((-0.07, 0.075), (-0.01, 0.085), (0.05, 0.075),
                                                         (-0.04, 0.035), (0.02, 0.04))]
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo', ventre='aves_passeriformes_ocre', peito='branco',
                   cabeca='aves_passeriformes_pardo', asa='preto', cauda='marrom_medio', bico='grafite', pata='cinza'),
        corpo=(0.95, 0.95, 1.0), cabeca=0.12, bico=dict(comp=0.08, r=0.02),
        cauda=dict(forma='reta', comp=0.24, larg=0.08, queda=22), inclinacao=24, perna=0.1,
        marcas_asa=pintas, corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
