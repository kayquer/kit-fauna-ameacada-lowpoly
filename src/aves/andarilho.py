"""Andarilho de pé no chão do campo: pardo-arenoso com o peito creme rajado de pardo, sobrancelha clara, pernas compridas, bico fino levemente curvo e cauda curta ruiva na base com faixa escura na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Geositta poeciloptera'
NOME = 'Andarilho'
NOME_EN = 'Campo miner'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.12


def corpo(ctx):
    M.estrias_corpo(ctx, 'aves_passeriformes_pardo', 8, -0.22, -0.02, 215, 320, tam=(0.01, 0.025, 0.007), semente=9)


def cabeca(ctx):
    M.sobrancelha(ctx, 'creme', ang=30, dy=0.05, comp=0.6, larg=0.1)
    M.garganta(ctx, 'creme', larg=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo_claro', ventre='creme', peito='bege',
                   cabeca='aves_passeriformes_pardo_claro', asa='aves_passeriformes_pardo', cauda='ruivo',
                   bico='grafite', pata='grafite'),
        corpo=(0.95, 1.0, 0.95), cabeca=0.11, bico=dict(comp=0.085, r=0.018, curva=0.12),
        cauda=dict(forma='reta', comp=0.2, larg=0.1, queda=-8), inclinacao=12, pose='chao', perna=0.2,
        marcas_asa=[(0.0, 0.03, 0.08, 0.02, 'ruivo')],
        marcas_cauda=[(0, 0.16, 0.07, 0.035, 'marrom_escuro')], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
