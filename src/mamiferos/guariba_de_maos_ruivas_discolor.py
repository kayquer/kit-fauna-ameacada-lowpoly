"""Guariba-de-mãos-ruivas (Alouatta discolor) de pé nas quatro patas: corpo preto com sela ruivo-dourada no dorso, mãos e pés vermelhos, cauda preênsil toda castanho-avermelhada e barba volumosa preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Alouatta discolor'
NOME = 'Guariba-de-mãos-ruivas'
NOME_EN = "Spix's red-handed howler"
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    ruivo = 'mamiferos_primatas_ruivo'
    A = M.primata(corpo=0.5, alt=0.3, larg=0.12, espes=0.13, cabeca=0.1, esc_cab=(1, 1.05, 1.05), membro=0.03,
                  cauda_comp=0.85, cauda_r=0.036, cauda_forma='prensil', dorso='preto', rosto='focinho',
                  mao=ruivo, pe=ruivo, cauda_cor='mamiferos_primatas_castanho_ruivo', orelha_tam=0)
    M.barba(A, 'preto', tam=1.45)
    M.sela(A, 'mamiferos_primatas_ruivo_claro', frente=-0.05, tras=0.5)


L.principal(__file__, construir)
