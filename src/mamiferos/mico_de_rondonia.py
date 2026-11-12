"""Mico-de-rondônia de pé nas quatro patas: corpo cinza com a barriga clara, rosto e orelhas nuas rosados, mancha branca na testa e cauda longa preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Mico rondoni'
NOME = 'Mico-de-rondônia'
NOME_EN = "Rondon's marmoset"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.5


def construir():
    A = M.primata(corpo=0.22, alt=0.13, larg=0.06, espes=0.064, cabeca=0.062, membro=0.014, cauda_comp=0.48,
                  cauda_r=0.02, cauda_forma='pendente', dorso='cinza', ventre='cinza_claro', peito='cinza_claro',
                  cauda_cor='preto', rosto='pele_rosa', orelha='pele_rosa', orelha_tam=0.42)
    M.faixa_testa(A, 'branco', alt=0.45)


L.principal(__file__, construir)
