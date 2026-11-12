"""Coperete pousado num galho: passarinho grande todo ruivo-ferrugem, com topete cheio e eriçado, cauda longa ruiva, bico escuro e olho claro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Pseudoseisura lophotes'
NOME = 'Coperete'
NOME_EN = 'Brown cacholote'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.26


def cabeca(ctx):
    M.crista(ctx, 'ferrugem', comp=1.0, alt=0.85, larg=0.55, para_tras=0.7)
    M.crista(ctx, 'aves_passeriformes_castanho', comp=0.7, alt=0.6, larg=0.75, para_tras=0.9)


def construir():
    M.passarinho(
        cores=dict(dorso='ferrugem', ventre='ruivo', cabeca='ferrugem', asa='aves_passeriformes_castanho',
                   cauda='ferrugem', bico='grafite', pata='grafite'),
        corpo=(1.0, 1.1, 1.0), cabeca=0.115, bico=dict(comp=0.1, r=0.026, angulo=-4),
        cauda=dict(forma='graduada', comp=0.45, larg=0.11, queda=32), inclinacao=30, perna=0.12,
        cabeca_extra=cabeca, cor_olho='aves_passeriformes_olho_claro')


L.principal(__file__, construir)
