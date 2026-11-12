"""Corredor-crestudo de pé no chão: corpo pardo todo rajado, peito creme com estrias escuras, topete fino e alto quase preto, bochecha ruiva, bico claro e pernas longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Coryphistera alaudina'
NOME = 'Corredor-crestudo'
NOME_EN = 'Lark-like brushrunner'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.16


def corpo(ctx):
    M.estrias_corpo(ctx, 'marrom_escuro', 10, -0.22, 0.05, 210, 330, tam=(0.01, 0.035, 0.008), semente=3)
    M.estrias_corpo(ctx, 'bege', 8, -0.1, 0.15, 60, 85, tam=(0.01, 0.04, 0.008), semente=5)


def cabeca(ctx):
    M.crista(ctx, 'marrom_escuro', comp=0.5, alt=1.5, larg=0.18, para_tras=0.35)
    M.na_cabeca(ctx, -5, 0.15, (0.32, 0.35, 0.2), 'ruivo')       # bochecha ruiva atrás do olho
    M.sobrancelha(ctx, 'bege', ang=38, dy=0.0, comp=0.55, larg=0.1)
    M.garganta(ctx, 'bege')


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_pardo', ventre='bege', peito='aves_passeriformes_pardo_claro',
                   cabeca='aves_passeriformes_pardo', asa='marrom_medio', cauda='marrom_escuro',
                   bico='aves_passeriformes_bico_rosado', pata='laranja'),
        corpo=(0.95, 1.05, 0.95), cabeca=0.11, bico=dict(comp=0.1, r=0.022, angulo=-6),
        cauda=dict(forma='reta', comp=0.3, larg=0.08, queda=-5), inclinacao=22, pose='chao', perna=0.18,
        marcas_asa=[(0.05, 0.06, 0.08, 0.015, 'bege')], corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
