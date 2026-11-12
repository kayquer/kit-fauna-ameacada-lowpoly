"""Choquinha-pequena pousada num galhinho: macho miúdo cinza de garganta preta, asas pretas com duas fileiras de pintas brancas e cauda bem curta com pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Myrmotherula minor'
NOME = 'Choquinha-pequena'
NOME_EN = "Salvadori's antwren"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.085


def cabeca(ctx):
    M.garganta(ctx, 'preto', larg=0.5, comp=0.5, desce=0.2)


def construir():
    pintas = [(y, z, 0.011, 0.01, 'branco') for y, z in ((-0.08, 0.075), (-0.02, 0.085), (0.04, 0.075),
                                                         (-0.05, 0.035), (0.01, 0.04), (0.07, 0.035))]
    M.passarinho(
        cores=dict(dorso='cinza_azulado', ventre='cinza_claro', peito='cinza', cabeca='cinza_azulado', asa='preto',
                   cauda='grafite', bico='preto', pata='cinza_azulado'),
        corpo=(1.0, 0.9, 1.0), cabeca=0.125, bico=dict(comp=0.075, r=0.018),
        cauda=dict(forma='reta', comp=0.14, larg=0.08, queda=20), inclinacao=22, perna=0.09,
        marcas_asa=pintas, marcas_cauda=[(0, 0.125, 0.05, 0.02, 'branco')], cabeca_extra=cabeca)


L.principal(__file__, construir)
