"""Vira-folha-cearense no chão da mata: marrom-escuro, com a garganta clara e o peito ruivo-ferrugem, bico longo e fino levemente curvo e cauda curta preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sclerurus cearensis'
NOME = 'Vira-folha-cearense'
NOME_EN = 'Ceara leaftosser'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.18


def cabeca(ctx):
    M.garganta(ctx, 'bege', larg=0.45, comp=0.4)


def construir():
    ctx = M.passarinho(
        cores=dict(dorso='marrom_escuro', ventre='marrom_medio', peito='ferrugem', cabeca='marrom_escuro',
                   asa='marrom_escuro', cauda='preto', bico='preto', pata='grafite'),
        corpo=(1.0, 1.05, 0.95), cabeca=0.11, bico=dict(comp=0.13, r=0.02, curva=0.12),
        cauda=dict(forma='reta', comp=0.2, larg=0.09, queda=0), inclinacao=8, pose='chao', perna=0.11,
        cabeca_extra=cabeca)
    # folhas secas no chão
    z = ctx['pes_z']
    for (x, y, r, cor) in ((0.12, -0.18, 30, 'terra'), (-0.14, 0.05, -20, 'caramelo'), (0.08, 0.2, 60, 'terra')):
        L.mancha((x, y, z - 0.004), (0.05, 0.09, 0.004), cor, rot=(0, 0, r))


L.principal(__file__, construir)
