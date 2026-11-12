"""Bugio-ruivo (macho) de pé nas quatro patas: pelagem toda vermelho-alaranjada com o dorso mais claro, barba volumosa sob a mandíbula, rosto preto e cauda preênsil erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Alouatta guariba clamitans'
NOME = 'Bugio-ruivo'
NOME_EN = 'Southern brown howler monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    ruivo = 'mamiferos_primatas_ruivo'
    A = M.primata(corpo=0.5, alt=0.3, larg=0.12, espes=0.13, cabeca=0.1, esc_cab=(1, 1.05, 1.05), membro=0.03,
                  cauda_comp=0.85, cauda_r=0.036, cauda_forma='prensil', dorso=ruivo, rosto='preto',
                  orelha_tam=0)
    M.barba(A, ruivo, tam=1.45)
    M.sela(A, 'mamiferos_primatas_ruivo_claro', frente=-0.25, tras=0.4)


L.principal(__file__, construir)
