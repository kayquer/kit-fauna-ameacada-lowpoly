"""Sauá-de-cara-preta de pé nas quatro patas: cabeça toda preta, corpo de pelo fofo amarelo-pardo, mãos e pés pretos e cauda longa e grossa caída ruivo-alaranjada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callicebus personatus'
NOME = 'Sauá-de-cara-preta'
NOME_EN = 'Atlantic titi'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    M.primata(corpo=0.3, alt=0.16, larg=0.08, espes=0.088, barriga=1.08, cabeca=0.078, esc_cab=(1.05, 1, 1),
              membro=0.019, cauda_comp=0.52, cauda_r=0.032, cauda_forma='pendente', dorso='mamiferos_primatas_loiro',
              cab='preto', rosto='preto', mao='preto', pe='preto', cauda_cor='ruivo', orelha_tam=0)


L.principal(__file__, construir)
