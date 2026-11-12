"""Maria-do-nordeste pousada num galhinho: miúda, de boné cinza, face e peito cor de camurça, costas verde-oliva, bordas amareladas nas penas da asa, barriga branca e bico achatado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Hemitriccus mirandae'
NOME = 'Maria-do-nordeste'
NOME_EN = 'Buff-breasted tody-tyrant'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def cabeca(ctx):
    M.coroa(ctx, 'cinza', comp=0.85, larg=0.6, dy=0.1)
    M.na_cabeca(ctx, -10, -0.15, (0.4, 0.6, 0.22), 'caramelo')     # face camurça
    M.garganta(ctx, 'bege', larg=0.5, comp=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='verde_oliva', ventre='branco', peito='caramelo', cabeca='verde_oliva', asa='marrom_escuro',
                   cauda='aves_passeriformes_oliva', bico='grafite', pata='pata'),
        corpo=(0.95, 0.95, 0.95), cabeca=0.125, bico=dict(comp=0.075, r=0.018, achatado=1.7),
        cauda=dict(forma='reta', comp=0.28, larg=0.08, queda=20), inclinacao=30, perna=0.09,
        marcas_asa=[(0.0, 0.07, 0.1, 0.012, 'amarelo_claro'), (0.08, 0.03, 0.1, 0.012, 'amarelo_claro')],
        cabeca_extra=cabeca)


L.principal(__file__, construir)
