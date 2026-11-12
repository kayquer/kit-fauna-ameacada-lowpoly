"""Macaco-prego-de-crista de pé nas quatro patas: corpo castanho-chocolate, membros e cauda pretos, cabeça preta com crista alta de pelos no alto e rosto pardo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Sapajus robustus'
NOME = 'Macaco-prego-de-crista'
NOME_EN = 'Crested capuchin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.95


def construir():
    A = M.primata(corpo=0.37, alt=0.24, larg=0.088, cabeca=0.086, membro=0.023, cauda_comp=0.64, cauda_r=0.029,
                  cauda_forma='arqueada', dorso='mamiferos_primatas_chocolate', cab='preto', rosto='castanho',
                  antebraco='preto', coxa='preto', cauda_cor='preto', orelha_tam=0)
    M.capuz(A, 'preto', frente=0.0, alto=0.3)
    M.topete(A, 'preto', alt=1.0, larg=0.5, y=-0.1)


L.principal(__file__, construir)
