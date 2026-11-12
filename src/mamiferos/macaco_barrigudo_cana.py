"""Macaco-barrigudo-cinzento de pé nas quatro patas: corpo robusto e barrigudo de pelo lanoso cinza, cabeça redonda e membros mais escuros, rosto preto e cauda preênsil grossa erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Lagothrix cana cana'
NOME = 'Macaco-barrigudo'
NOME_EN = 'Grey woolly monkey'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.3


def construir():
    cinza = 'mamiferos_primatas_cinza_lanudo'
    A = M.primata(corpo=0.46, alt=0.29, larg=0.13, espes=0.14, barriga=1.18, cabeca=0.1, esc_cab=(1.05, 1, 1),
                  membro=0.033, cauda_comp=0.85, cauda_r=0.042, cauda_forma='prensil',
                  dorso=cinza, cab='grafite', rosto='preto', antebraco='grafite', perna='grafite',
                  orelha_tam=0)
    M.capuz(A, 'grafite', frente=0.15, alto=0.25)


L.principal(__file__, construir)
