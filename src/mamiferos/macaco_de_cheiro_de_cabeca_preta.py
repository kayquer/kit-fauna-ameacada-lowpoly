"""Macaco-de-cheiro-de-cabeça-preta de pé nas quatro patas: boné e dorso pretos, máscara branca em volta dos olhos com focinho preto, flancos cinza, antebraços, mãos e pés amarelos e cauda longa caída de ponta preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Saimiri vanzolinii'
NOME = 'Macaco-de-cheiro-de-cabeça-preta'
NOME_EN = 'Black squirrel monkey'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.7


def construir():
    amarelo = 'mamiferos_primatas_amarelo_saimiri'
    A = M.primata(corpo=0.28, alt=0.17, larg=0.064, espes=0.068, cabeca=0.07, esc_cab=(0.95, 1.08, 1.0),
                  membro=0.016, cauda_comp=0.6, cauda_r=0.018, cauda_forma='pendente',
                  dorso='cinza', antebraco=amarelo, perna=amarelo, cab='branco', rosto='branco', focinho='preto',
                  cauda_cor='cinza', cauda_ponta='preto', ponta_frac=0.3, orelha='branco', orelha_tam=0.3)
    M.capuz(A, 'preto', frente=0.15, alto=0.4)
    M.sela(A, 'preto', frente=-0.35, tras=0.5, escala=1.02)


L.principal(__file__, construir)
