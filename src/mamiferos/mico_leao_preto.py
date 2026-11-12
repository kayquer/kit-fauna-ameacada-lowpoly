"""Mico-leão-preto de pé nas quatro patas: todo preto com juba cheia em volta do rosto, garupa e coxas laranja-douradas e cauda longa caída."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Leontopithecus chrysopygus'
NOME = 'Mico-leão-preto'
NOME_EN = 'Black lion tamarin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.65


def construir():
    ouro = 'mamiferos_primatas_ouro_vivo'
    A = M.primata(corpo=0.24, alt=0.15, larg=0.07, espes=0.075, cabeca=0.075, membro=0.017, cauda_comp=0.5,
                  cauda_r=0.024, cauda_forma='pendente', dorso='preto', garupa=ouro, coxa=ouro, perna='preto',
                  cauda_cor='preto', rosto='mamiferos_primatas_pele_cinza', orelha_tam=0)
    M.juba(A, 'preto', tam=1.5)


L.principal(__file__, construir)
