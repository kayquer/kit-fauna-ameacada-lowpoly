"""Mico-leão-dourado de pé nas quatro patas: pelagem toda laranja-dourada, juba cheia em volta do rosto nu escuro e cauda longa caída."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Leontopithecus rosalia'
NOME = 'Mico-leão-dourado'
NOME_EN = 'Golden lion tamarin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.6


def construir():
    ouro = 'mamiferos_primatas_ouro_vivo'
    A = M.primata(corpo=0.24, alt=0.15, larg=0.07, espes=0.075, cabeca=0.075, membro=0.017, cauda_comp=0.5, cauda_r=0.024,
                  cauda_forma='pendente', dorso=ouro, rosto='mamiferos_primatas_pele_cinza', orelha_tam=0)
    M.juba(A, ouro, tam=1.5)


L.principal(__file__, construir)
