"""Mico-leão-da-cara-preta de pé nas quatro patas: corpo laranja-dourado, cabeça e juba pretas, antebraços pretos e cauda longa caída preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Leontopithecus caissara'
NOME = 'Mico-leão-da-cara-preta'
NOME_EN = 'Superagüi lion tamarin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.65


def construir():
    ouro = 'mamiferos_primatas_ouro_vivo'
    A = M.primata(corpo=0.24, alt=0.15, larg=0.07, espes=0.075, cabeca=0.075, membro=0.017, cauda_comp=0.5,
                  cauda_r=0.024, cauda_forma='pendente', dorso=ouro, antebraco='preto', mao='preto',
                  cauda_cor='preto', rosto='focinho', orelha_tam=0)
    M.juba(A, 'preto', tam=1.5)


L.principal(__file__, construir)
