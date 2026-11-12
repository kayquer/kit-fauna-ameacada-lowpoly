"""Guariba (Alouatta ululata, fêmea) de pé nas quatro patas: pelagem castanho-avermelhada escura, cabeça e barba volumosa mais escuras, mãos e pés dourados e cauda preênsil erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Alouatta ululata'
NOME = 'Guariba'
NOME_EN = 'Maranhão red-handed howler'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.1


def construir():
    castanho = 'mamiferos_primatas_castanho_ruivo'
    dourado = 'dourado'
    A = M.primata(corpo=0.5, alt=0.3, larg=0.12, espes=0.13, cabeca=0.1, esc_cab=(1, 1.05, 1.05), membro=0.03,
                  cauda_comp=0.85, cauda_r=0.036, cauda_forma='prensil', dorso=castanho, cab='marrom_escuro',
                  rosto='focinho', mao=dourado, pe=dourado, orelha_tam=0)
    M.barba(A, 'marrom_escuro', tam=1.45)


L.principal(__file__, construir)
