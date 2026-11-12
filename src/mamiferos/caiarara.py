"""Caiarara de pé nas quatro patas: macaco-prego esguio de membros longos, ombros e braços cinza-prateados, dorso e pernas castanhos, boné escuro estreito em V no alto da cabeça clara e cauda com a ponta enrolada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Cebus kaapori'
NOME = 'Caiarara'
NOME_EN = "Ka'apor capuchin"
CATEGORIA = 'CR'
TAMANHO_REAL = 1.0


def construir():
    prata = 'mamiferos_primatas_cinza_prateado'
    A = M.primata(corpo=0.36, alt=0.29, alt_q=0.27, larg=0.075, espes=0.08, cabeca=0.08, membro=0.019,
                  cauda_comp=0.7, cauda_r=0.024, cauda_forma='arqueada', dorso=prata, garupa='castanho',
                  braco=prata, antebraco='castanho', cab='bege', rosto='bege', cauda_cor='castanho',
                  cauda_ponta='marrom_escuro', ponta_frac=0.35, orelha='bege', orelha_tam=0.22)
    M.capuz(A, 'marrom_escuro', frente=0.25, alto=0.42)


L.principal(__file__, construir)
