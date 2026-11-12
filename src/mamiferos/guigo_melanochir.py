"""Guigó (Callicebus melanochir) de pé nas quatro patas: corpo de pelo fofo cinza-mesclado com o dorso castanho-avermelhado, rosto escuro, mãos e pés pretos e cauda grossa caída castanha."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callicebus melanochir'
NOME = 'Guigó'
NOME_EN = 'Coastal black-handed titi'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    cutia = 'mamiferos_primatas_cutia'
    A = M.primata(corpo=0.3, alt=0.16, larg=0.08, espes=0.088, barriga=1.08, cabeca=0.078, esc_cab=(1.05, 1, 1),
                  membro=0.019, cauda_comp=0.52, cauda_r=0.032, cauda_forma='pendente', dorso=cutia,
                  rosto='grafite', mao='preto', pe='preto', antebraco='grafite',
                  cauda_cor='mamiferos_primatas_castanho_ruivo', orelha_tam=0)
    M.sela(A, 'mamiferos_primatas_castanho_ruivo', frente=-0.1, tras=0.5)


L.principal(__file__, construir)
