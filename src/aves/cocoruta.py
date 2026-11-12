"""Cocoruta pousada num galho: guaracava cinza-oliva de topete curto, duas faixas brancas na asa escura, garganta cinza clara e barriga esbranquiçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Elaenia ridleyana'
NOME = 'Cocoruta'
NOME_EN = 'Noronha elaenia'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.16


def cabeca(ctx):
    M.crista(ctx, 'cinza_azulado', comp=0.7, alt=0.45, larg=0.5, para_tras=0.8)
    M.garganta(ctx, 'cinza_claro', larg=0.5, comp=0.45)


def construir():
    M.passarinho(
        cores=dict(dorso='aves_passeriformes_oliva', ventre='creme', peito='cinza_claro', cabeca='cinza_azulado',
                   asa='grafite', cauda='grafite', bico='grafite', pata='grafite'),
        corpo=(0.95, 1.05, 0.95), cabeca=0.115, bico=dict(comp=0.075, r=0.02, achatado=1.3),
        cauda=dict(forma='reta', comp=0.34, larg=0.09, queda=22), inclinacao=34, perna=0.1,
        marcas_asa=[(-0.03, 0.08, 0.1, 0.012, 'branco'), (0.05, 0.04, 0.1, 0.012, 'branco')],
        cabeca_extra=cabeca)


L.principal(__file__, construir)
