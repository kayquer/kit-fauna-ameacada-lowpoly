"""Muriqui-do-sul de pé nas quatro patas: o maior macaco das Américas, pelagem toda bege-acinzentada, rosto inteiramente preto, membros longos e cauda preênsil comprida erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Brachyteles arachnoides'
NOME = 'Muriqui-do-sul'
NOME_EN = 'Southern muriqui'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.6


def construir():
    M.primata(corpo=0.48, alt=0.42, alt_q=0.39, larg=0.11, espes=0.115, barriga=1.05, cabeca=0.088,
              esc_cab=(1, 1.08, 1), membro=0.026, cauda_comp=1.05, cauda_r=0.032, cauda_forma='prensil',
              dorso='mamiferos_primatas_bege_muriqui', rosto='preto', orelha_tam=0)


L.principal(__file__, construir)
