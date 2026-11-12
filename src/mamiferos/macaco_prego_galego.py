"""Macaco-prego-galego de pé nas quatro patas: pelagem toda amarelo-dourada clara, boné esbranquiçado no alto da cabeça, rosto rosado e cauda com a ponta enrolada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Sapajus flavius'
NOME = 'Macaco-prego-galego'
NOME_EN = 'Blond capuchin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.85


def construir():
    loiro = 'mamiferos_primatas_loiro'
    A = M.primata(corpo=0.36, alt=0.24, larg=0.085, cabeca=0.085, membro=0.022, cauda_comp=0.62, cauda_r=0.028,
                  cauda_forma='arqueada', dorso=loiro, rosto='pele_rosa', mao='caramelo', pe='caramelo',
                  orelha='pele_rosa', orelha_tam=0.25)
    M.capuz(A, 'mamiferos_primatas_creme', frente=0.05, alto=0.32)


L.principal(__file__, construir)
