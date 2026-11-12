"""Cigarra-verdadeira pousada num bambu: macho cinza-azulado de barriga esbranquiçada, garganta clara, espelho branco na asa escura e bico cônico grosso e curvo amarelo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_passeriformes as M  # noqa: E402

ESPECIE = 'Sporophila falcirostris'
NOME = 'Cigarra-verdadeira'
NOME_EN = "Temminck's seedeater"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.11


def cabeca(ctx):
    M.garganta(ctx, 'cinza_claro', larg=0.45, comp=0.4)


def construir():
    M.passarinho(
        cores=dict(dorso='cinza_azulado', ventre='cinza_claro', peito='cinza', cabeca='cinza_azulado', asa='grafite',
                   cauda='grafite', bico='bico_amarelo', pata='grafite'),
        corpo=(1.0, 1.0, 1.0), cabeca=0.13, bico=dict(comp=0.09, r=0.044, curva=0.25, angulo=-4),
        cauda=dict(comp=0.27, queda=18), inclinacao=26, perna=0.1,
        marcas_asa=[(-0.02, 0.0, 0.025, 0.02, 'branco')], cabeca_extra=cabeca, galho_cor='verde_oliva')


L.principal(__file__, construir)
