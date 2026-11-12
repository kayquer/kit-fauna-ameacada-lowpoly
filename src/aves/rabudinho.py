"""Rabudinho pousado num galhinho: passarinho miúdo pardo-acinzentado de topete curto rajado, garganta clara e uma cauda muito comprida e afilada, mais longa que o corpo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Leptasthenura platensis'
NOME = 'Rabudinho'
NOME_EN = 'Tufted tit-spinetail'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.16


def cabeca(ctx):
    M.crista(ctx, 'marrom_escuro', comp=0.6, alt=0.55, larg=0.35, para_tras=0.8)
    M.na_cabeca(ctx, 70, 0.1, (0.08, 0.5, 0.2), 'bege')            # rajado do boné
    M.garganta(ctx, 'branco', larg=0.45)
    M.sobrancelha(ctx, 'bege', ang=35, comp=0.5, larg=0.1)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo', ventre='aves_passeriformes_pardo_claro', peito='bege',
                   cabeca='aves_passeriformes_pardo', asa='marrom_medio', cauda='marrom_medio', bico='grafite',
                   pata='grafite'),
        corpo=(0.85, 0.95, 0.85), cabeca=0.1, bico=dict(comp=0.06, r=0.018),
        cauda=dict(forma='pontuda', comp=0.75, larg=0.07, queda=18), inclinacao=20, perna=0.1,
        marcas_cauda=[(0.025, 0.4, 0.008, 0.3, 'marrom_escuro')], cabeca_extra=cabeca)


L.principal(__file__, construir)
