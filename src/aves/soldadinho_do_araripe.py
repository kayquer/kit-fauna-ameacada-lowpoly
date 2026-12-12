"""Soldadinho-do-araripe macho pousado num galho: corpo todo branco, asas e cauda pretas e um topete vermelho que se projeta da testa sobre o bico e continua como capa vermelha pela nuca até o meio das costas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Antilophia bokermanni'
NOME = 'Soldadinho-do-araripe'
NOME_EN = 'Araripe manakin'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.15


def corpo(ctx):
    # capa vermelha descendo da nuca até o meio das costas
    for y, larg in ((-0.2, 0.075), (-0.12, 0.085), (-0.04, 0.08), (0.04, 0.06)):
        M.mancha_corpo(ctx, 90, y, (larg, 0.06, 0.02), 'vermelho', espelhar=False)


def cabeca(ctx):
    hx, hy, hz = ctx['H']
    cr = ctx['cr']
    # alto da cabeça vermelho
    M.coroa(ctx, 'vermelho', comp=0.95, larg=0.6, dy=0.05)
    # topete frontal: lâmina vermelha saindo da testa e apontando para a frente, por cima do bico
    L.lamina([(0.2 * cr, 0.0), (-0.35 * cr, 0.05 * cr), (-1.15 * cr, 0.55 * cr), (-0.9 * cr, 0.75 * cr),
              (-0.2 * cr, 0.55 * cr), (0.35 * cr, 0.35 * cr)], 0.4 * cr, 'vermelho', pos=(hx, hy, hz + 0.6 * cr))


def construir():
    M.passarinho(
        cores=dict(dorso='branco', ventre='branco', cabeca='branco', asa='preto', cauda='preto', bico='grafite',
                   pata='aves_passeriformes_bico_rosado'),
        corpo=(1.05, 1.0, 1.05), cabeca=0.12, bico=dict(comp=0.05, r=0.024),
        cauda=dict(forma='reta', comp=0.3, larg=0.1, queda=16), inclinacao=22, perna=0.1,
        asa=dict(comp=1.15, alt=1.05), corpo_extra=corpo, cabeca_extra=cabeca)


L.principal(__file__, construir)
