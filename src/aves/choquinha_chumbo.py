"""Choquinha-chumbo pousada num galho: macho cinza-chumbo escuro com garganta e peito pretos, pintas brancas nas coberteiras da asa, cabeça grande e bico grosso de ponta em gancho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Dysithamnus plumbeus'
NOME = 'Choquinha-chumbo'
NOME_EN = 'Plumbeous antvireo'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def cabeca(ctx):
    M.garganta(ctx, 'preto', larg=0.55, comp=0.5, desce=0.4)


def construir():
    pintas = [(y, z, 0.011, 0.01, 'branco') for y, z in ((-0.1, 0.07), (-0.04, 0.085), (0.02, 0.08),
                                                         (-0.07, 0.035), (-0.01, 0.04))]
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_chumbo', ventre='aves_passeriformes_chumbo', peito='grafite',
                   cabeca='aves_passeriformes_chumbo', asa='grafite', cauda='grafite', bico='preto', pata='cinza'),
        corpo=(1.0, 0.95, 1.0), cabeca=0.135, bico=dict(comp=0.075, r=0.028, gancho=True),
        cauda=dict(forma='reta', comp=0.24, larg=0.09, queda=22), inclinacao=24, perna=0.1,
        marcas_asa=pintas, cabeca_extra=cabeca)


L.principal(__file__, construir)
