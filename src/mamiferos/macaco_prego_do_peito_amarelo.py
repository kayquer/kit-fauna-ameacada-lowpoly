"""Macaco-prego-do-peito-amarelo de pé nas quatro patas: dorso castanho-escuro, membros e cauda pretos, peito, barriga e braços ruivo-dourados, boné preto com dois tufos e rosto claro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Sapajus xanthosternos'
NOME = 'Macaco-prego-do-peito-amarelo'
NOME_EN = 'Golden-bellied capuchin'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.95


def construir():
    ouro = 'mamiferos_primatas_ouro_vivo'
    A = M.primata(corpo=0.37, alt=0.24, larg=0.088, cabeca=0.086, membro=0.023, cauda_comp=0.64, cauda_r=0.029,
                  cauda_forma='arqueada', dorso='marrom_escuro', ventre=ouro, peito=ouro, braco=ouro,
                  antebraco='preto', coxa='preto', cauda_cor='preto', cab='marrom_escuro', rosto='bege',
                  orelha_tam=0)
    M.capuz(A, 'preto', frente=0.0, alto=0.32)
    M.chifrinhos(A, 'preto', alt=0.5)


L.principal(__file__, construir)
