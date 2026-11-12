"""Guigó-da-caatinga de pé nas quatro patas: corpo de pelo fofo bege-claro mesclado, faixa preta na testa sobre o rosto preto, mãos e pés pretos e cauda grossa caída castanho-avermelhada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callicebus barbarabrownae'
NOME = 'Guigó-da-caatinga'
NOME_EN = "Barbara Brown's titi"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.85


def construir():
    A = M.primata(corpo=0.3, alt=0.16, larg=0.08, espes=0.088, barriga=1.08, cabeca=0.078, esc_cab=(1.05, 1, 1),
                  membro=0.019, cauda_comp=0.52, cauda_r=0.032, cauda_forma='pendente', dorso='palha',
                  rosto='preto', mao='preto', pe='preto', cauda_cor='mamiferos_primatas_castanho_ruivo',
                  orelha='mamiferos_primatas_creme', orelha_tam=0.28)
    M.faixa_testa(A, 'preto', alt=0.5)
    M.manchas_dorso(A, 'pardo', 12, (0.014, 0.03, 0.007), seed=8)


L.principal(__file__, construir)
