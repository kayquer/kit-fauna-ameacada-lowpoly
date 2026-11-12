"""Papa-formiga-do-sincorá pousado numa pedra do campo rupestre: macho pardo-acinzentado em cima, face, garganta e peito pretos contornados por uma faixa branca que desce da sobrancelha pelos flancos, pintas brancas na asa e cauda longa de pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Formicivora grantsaui'
NOME = 'Papa-formiga-do-sincorá'
NOME_EN = 'Sincora antwren'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def corpo(ctx):
    for y in (-0.21, -0.12, -0.03, 0.06):
        M.mancha_corpo(ctx, 18, y, (0.02, 0.06, 0.01), 'branco')     # faixa branca do flanco


def cabeca(ctx):
    M.na_cabeca(ctx, -20, -0.1, (0.4, 0.65, 0.22), 'preto')
    M.garganta(ctx, 'preto', larg=0.55, comp=0.5, desce=0.4)
    M.sobrancelha(ctx, 'branco', ang=26, dy=0.05, comp=0.8, larg=0.1)


def construir():
    pintas = [(y, z, 0.012, 0.01, 'branco') for y, z in ((-0.07, 0.07), (-0.01, 0.08), (0.05, 0.07),
                                                         (-0.04, 0.03), (0.02, 0.035))]
    ctx = M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo', ventre='grafite', peito='preto', cabeca='aves_passeriformes_pardo',
                   asa='grafite', cauda='preto', bico='preto', pata='grafite'),
        corpo=(0.9, 1.0, 0.95), cabeca=0.115, bico=dict(comp=0.085, r=0.018),
        cauda=dict(forma='graduada', comp=0.42, larg=0.08, queda=10), inclinacao=24, pose='chao', perna=0.1,
        marcas_asa=pintas, marcas_cauda=[(0.035, 0.32, 0.02, 0.03, 'branco')], corpo_extra=corpo,
        cabeca_extra=cabeca)
    # pedra de quartzito sob os pés
    z = ctx['pes_z']
    L.esfera(0.2, (0.0, 0.02, z - 0.115), 'pedra', escala=(1.1, 1.3, 0.6))
    L.esfera(0.12, (0.12, 0.18, z - 0.15), 'concreto_escuro', escala=(1.0, 1.2, 0.7))


L.principal(__file__, construir)
