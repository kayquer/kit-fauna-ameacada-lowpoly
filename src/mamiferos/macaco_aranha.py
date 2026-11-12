"""Macaco-aranha-de-barriga-branca de pé nas quatro patas: dorso e membros castanho-escuros, peito, barriga e dentro das coxas amarelo-claros, mancha triangular clara na testa, membros longos e cauda preênsil comprida."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Ateles belzebuth'
NOME = 'Macaco-aranha'
NOME_EN = 'White-bellied spider monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.4


def construir():
    claro = 'mamiferos_primatas_loiro'
    A = M.primata(corpo=0.4, alt=0.44, alt_q=0.4, larg=0.08, espes=0.085, cabeca=0.08, esc_cab=(1, 1.05, 1),
                  membro=0.02, cauda_comp=1.05, cauda_r=0.024, cauda_forma='prensil',
                  dorso='marrom_escuro', ventre=claro, peito=claro, coxa=claro, perna='marrom_escuro',
                  rosto='mamiferos_primatas_pele_cinza', orelha_tam=0)
    M.faixa_testa(A, claro, alt=0.45)


L.principal(__file__, construir)
