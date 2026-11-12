"""Guariba-de-mãos-ruivas (Alouatta belzebul) de pé nas quatro patas: corpo todo preto com mãos, pés e ponta da cauda ruivos, barba volumosa sob a mandíbula e cauda preênsil erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Alouatta belzebul'
NOME = 'Guariba-de-mãos-ruivas'
NOME_EN = 'Red-handed howler monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    ruivo = 'mamiferos_primatas_ruivo_claro'
    A = M.primata(corpo=0.5, alt=0.3, larg=0.12, espes=0.13, cabeca=0.1, esc_cab=(1, 1.05, 1.05), membro=0.03,
                  cauda_comp=0.85, cauda_r=0.036, cauda_forma='prensil', dorso='preto', rosto='focinho',
                  mao=ruivo, pe=ruivo, cauda_ponta=ruivo, ponta_frac=0.3, orelha_tam=0)
    M.barba(A, 'preto', tam=1.45)


L.principal(__file__, construir)
