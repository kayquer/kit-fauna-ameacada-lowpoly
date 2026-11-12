"""Gravatazeiro pousado num galho: macho esguio cinza-ardósia de babador preto, pintas brancas nas coberteiras da asa, olho vermelho e cauda longa e escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Rhopornis ardesiacus'
NOME = 'Gravatazeiro'
NOME_EN = 'Slender antbird'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.17


def cabeca(ctx):
    M.garganta(ctx, 'preto', larg=0.5, comp=0.5, desce=0.5)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_chumbo', ventre='cinza', peito='cinza', cabeca='aves_passeriformes_chumbo',
                   asa='grafite', cauda='grafite', bico='preto', pata='cinza_azulado'),
        corpo=(0.85, 1.1, 0.9), cabeca=0.105, bico=dict(comp=0.095, r=0.02),
        cauda=dict(forma='graduada', comp=0.5, larg=0.08, queda=20), inclinacao=22, perna=0.13,
        marcas_asa=[(-0.08, 0.07, 0.012, 0.01, 'branco'), (-0.02, 0.08, 0.012, 0.01, 'branco'),
                    (0.04, 0.07, 0.012, 0.01, 'branco'), (-0.05, 0.035, 0.012, 0.01, 'branco'),
                    (0.01, 0.04, 0.012, 0.01, 'branco')],
        cabeca_extra=cabeca, cor_olho='vermelho')


L.principal(__file__, construir)
