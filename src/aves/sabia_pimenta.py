"""Sabiá-pimenta pousado num galho: macho de capuz preto, costas e asas verde-oliva, peito e barriga amarelo-oliva, olho vermelho e bico curto acinzentado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Carpornis melanocephala'
NOME = 'Sabiá-pimenta'
NOME_EN = 'Black-headed berryeater'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.21


def corpo(ctx):
    M.estrias_corpo(ctx, 'verde_oliva', 8, -0.15, 0.1, 220, 320, tam=(0.035, 0.008, 0.006), semente=7)   # barrado fino


def construir():
    M.passarinho(
        cores=dict(dorso='verde_oliva', ventre='aves_passeriformes_oliva_amarelo', cabeca='preto',
                   asa='verde_musgo', cauda='verde_musgo', bico='aves_passeriformes_bico_cinza', pata='grafite'),
        corpo=(1.1, 1.05, 1.05), cabeca=0.125, bico=dict(comp=0.065, r=0.03),
        cauda=dict(forma='reta', comp=0.32, larg=0.1, queda=20), inclinacao=26, perna=0.1,
        corpo_extra=corpo, cor_olho='vermelho')


L.principal(__file__, construir)
