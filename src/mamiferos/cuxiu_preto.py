"""Cuxiú-preto de pé nas quatro patas: todo preto com o dorso castanho-escuro, barba volumosa e dois tufos arredondados sobre as têmporas e cauda grossa e peluda caída em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Chiropotes satanas'
NOME = 'Cuxiú-preto'
NOME_EN = 'Black bearded saki'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.85


def construir():
    A = M.primata(corpo=0.36, alt=0.22, larg=0.085, espes=0.09, cabeca=0.075, membro=0.02, cauda_comp=0.5,
                  cauda_r=0.04, cauda_forma='peluda', cauda_lados=6, dorso='preto', rosto='focinho', orelha_tam=0)
    M.barba(A, 'preto', tam=1.3)
    M.temporas(A, 'preto', tam=1.05)
    M.sela(A, 'marrom_escuro', frente=-0.2, tras=0.45)


L.principal(__file__, construir)
