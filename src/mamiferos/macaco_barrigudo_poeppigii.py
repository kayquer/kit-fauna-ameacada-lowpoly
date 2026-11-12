"""Macaco-barrigudo-ruivo de pé nas quatro patas: corpo robusto e barrigudo de pelo lanoso castanho-avermelhado, cabeça redonda escura de rosto preto e cauda preênsil grossa erguida com a ponta enrolada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Lagothrix poeppigii'
NOME = 'Macaco-barrigudo'
NOME_EN = 'Silvery woolly monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.3


def construir():
    ruivo = 'mamiferos_primatas_castanho_ruivo'
    A = M.primata(corpo=0.46, alt=0.29, larg=0.13, espes=0.14, barriga=1.18, cabeca=0.1, esc_cab=(1.05, 1, 1),
                  membro=0.034, cauda_comp=0.9, cauda_r=0.044, cauda_forma='prensil',
                  dorso=ruivo, cab='marrom_escuro', rosto='preto', mao='marrom_escuro', pe='marrom_escuro',
                  orelha_tam=0)
    M.capuz(A, 'marrom_escuro', frente=0.15, alto=0.25)


L.principal(__file__, construir)
