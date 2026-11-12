"""Guigó (Callicebus coimbrai) de pé nas quatro patas: corpo de pelo fofo cinza-mesclado, alto da cabeça e rosto pretos com tufos brancos nas orelhas, mãos e pés pretos e cauda grossa caída laranja."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callicebus coimbrai'
NOME = 'Guigó'
NOME_EN = "Coimbra Filho's titi"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.85


def construir():
    cutia = 'mamiferos_primatas_cutia'
    A = M.primata(corpo=0.3, alt=0.16, larg=0.08, espes=0.088, barriga=1.08, cabeca=0.078, esc_cab=(1.05, 1, 1),
                  membro=0.019, cauda_comp=0.52, cauda_r=0.032, cauda_forma='pendente', dorso=cutia, cab=cutia,
                  rosto='preto', antebraco='preto', mao='preto', perna='preto', pe='preto', cauda_cor='laranja',
                  orelha_tam=0)
    M.capuz(A, 'preto', frente=-0.1, alto=0.3)
    M.tufos(A, 'mamiferos_primatas_creme', tam=0.75, abre=10)


L.principal(__file__, construir)
