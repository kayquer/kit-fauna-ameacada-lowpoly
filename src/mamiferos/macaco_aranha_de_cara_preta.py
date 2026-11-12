"""Macaco-aranha-de-cara-preta de pé nas quatro patas: todo preto, inclusive o rosto, com braços e pernas muito longos e finos, cabeça pequena e cauda preênsil comprida erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Ateles chamek'
NOME = 'Macaco-aranha-de-cara-preta'
NOME_EN = 'Black-faced black spider monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.4


def construir():
    A = M.primata(corpo=0.4, alt=0.44, alt_q=0.4, larg=0.08, espes=0.085, cabeca=0.08, esc_cab=(1, 1.05, 1),
                  membro=0.02, cauda_comp=1.05, cauda_r=0.024, cauda_forma='prensil',
                  dorso='preto', rosto='focinho', orelha_tam=0)
    # pele nua um pouco mais clara em volta dos olhos
    M.mascara(A, 'grafite', tam=0.9)


L.principal(__file__, construir)
