"""Mico-leão-da-cara-dourada de pé nas quatro patas: corpo preto, juba e rosto emoldurados de laranja-dourado, antebraços dourados e cauda longa caída preta com a base dourada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Leontopithecus chrysomelas'
NOME = 'Mico-leão-da-cara-dourada'
NOME_EN = 'Golden-headed lion tamarin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.6


def construir():
    ouro = 'mamiferos_primatas_ouro_vivo'
    A = M.primata(corpo=0.24, alt=0.15, larg=0.07, espes=0.075, cabeca=0.075, membro=0.017, cauda_comp=0.5,
                  cauda_r=0.024, cauda_forma='pendente', dorso='preto', antebraco=ouro, mao=ouro,
                  cauda_cor=ouro, cauda_ponta='preto', ponta_frac=0.75,
                  rosto='mamiferos_primatas_pele_cinza', orelha_tam=0)
    M.juba(A, ouro, tam=1.5)


L.principal(__file__, construir)
