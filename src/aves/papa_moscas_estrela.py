"""Papa-moscas-estrela pousado num galhinho: miúdo, de cabeça ruiva, garganta branca, faixa cinza no peito, costas verde-oliva, bico achatado e cauda preta bem bifurcada com pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Hemitriccus furcatus'
NOME = 'Papa-moscas-estrela'
NOME_EN = 'Fork-tailed pygmy-tyrant'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.11


def cabeca(ctx):
    M.garganta(ctx, 'branco', larg=0.5, comp=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='verde_oliva', ventre='branco', peito='cinza', cabeca='ferrugem', asa='grafite',
                   cauda='preto', bico='grafite', pata='cinza_claro'),
        corpo=(0.9, 0.95, 0.95), cabeca=0.125, bico=dict(comp=0.075, r=0.018, achatado=1.8),
        cauda=dict(forma='bifurcada', comp=0.42, larg=0.08, queda=20), inclinacao=30, perna=0.09,
        marcas_asa=[(0.02, 0.06, 0.1, 0.012, 'amarelo_claro')],
        marcas_cauda=[(0.06, 0.4, 0.02, 0.03, 'branco')], cabeca_extra=cabeca)


L.principal(__file__, construir)
