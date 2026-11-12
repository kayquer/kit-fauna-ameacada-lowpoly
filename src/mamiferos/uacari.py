"""Uacari-da-neblina de pé nas quatro patas: cabeça calva de rosto preto, ombros e braços pretos, dorso, coxas e cauda curta castanho-avermelhados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Cacajao hosomi'
NOME = 'Uacari'
NOME_EN = 'Neblina uakari'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.65


def construir():
    ruivo = 'mamiferos_primatas_castanho_ruivo'
    M.primata(corpo=0.38, alt=0.25, larg=0.1, espes=0.105, cabeca=0.075, esc_cab=(0.95, 1.0, 1.05), membro=0.024,
              cauda_comp=0.2, cauda_r=0.032, cauda_forma='curta', dorso='preto', garupa=ruivo, coxa=ruivo,
              perna='preto', cab='preto', rosto='focinho', cauda_cor=ruivo, orelha='focinho', orelha_tam=0.25,
              pescoco_baixo=0.01)


L.principal(__file__, construir)
