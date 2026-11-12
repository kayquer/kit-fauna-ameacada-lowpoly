"""Fruxu-baiano pousado ereto num galho: tangarazinho verde-oliva com faixa amarela no alto da cabeça, garganta acinzentada, barriga amarela clara e olho claro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Neopelma aurifrons'
NOME = 'Fruxu-baiano'
NOME_EN = "Wied's tyrant-manakin"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.coroa(ctx, 'amarelo_ouro', comp=0.9, larg=0.25, dy=-0.05)
    M.garganta(ctx, 'cinza_claro', larg=0.5, comp=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='verde_oliva', ventre='amarelo_claro', peito='aves_passeriformes_oliva_amarelo',
                   cabeca='verde_oliva', asa='verde_musgo', cauda='verde_musgo', bico='aves_passeriformes_bico_cinza',
                   pata='cinza'),
        corpo=(0.95, 1.0, 1.0), cabeca=0.12, bico=dict(comp=0.065, r=0.02, achatado=1.3),
        cauda=dict(forma='reta', comp=0.3, larg=0.08, queda=22), inclinacao=40, perna=0.09,
        cabeca_extra=cabeca, cor_olho='aves_passeriformes_olho_claro')


L.principal(__file__, construir)
