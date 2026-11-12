"""Macaco-prego (Sapajus cay) de pé nas quatro patas: corpo pardo-amarelado, boné castanho-escuro com dois tufinhos, rosto claro, antebraços e pernas escuros e cauda com a ponta enrolada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Sapajus cay'
NOME = 'Macaco-prego'
NOME_EN = "Azara's capuchin"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.9


def construir():
    A = M.primata(corpo=0.36, alt=0.24, larg=0.085, cabeca=0.085, membro=0.022, cauda_comp=0.62, cauda_r=0.028,
                  cauda_forma='arqueada', dorso='caramelo', cab='caramelo', rosto='bege',
                  antebraco='marrom_escuro', perna='marrom_escuro', cauda_cor='castanho', cauda_ponta='marrom_escuro',
                  ponta_frac=0.4, orelha='bege', orelha_tam=0.25)
    M.capuz(A, 'marrom_escuro', frente=0.0, alto=0.32)
    M.chifrinhos(A, 'marrom_escuro', alt=0.45)


L.principal(__file__, construir)
