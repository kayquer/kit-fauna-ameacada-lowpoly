"""Coatá-da-testa-branca de pé nas quatro patas: todo preto com a testa e as costeletas brancas em volta do rosto, membros muito longos e cauda preênsil comprida erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Ateles marginatus'
NOME = 'Coatá-da-testa-branca'
NOME_EN = 'White-cheeked spider monkey'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.4


def construir():
    A = M.primata(corpo=0.4, alt=0.44, alt_q=0.4, larg=0.08, espes=0.085, cabeca=0.08, esc_cab=(1, 1.05, 1),
                  membro=0.02, cauda_comp=1.05, cauda_r=0.024, cauda_forma='prensil',
                  dorso='preto', rosto='mamiferos_primatas_pele_cinza', orelha_tam=0)
    M.faixa_testa(A, 'branco', alt=0.5)
    # costeletas brancas dos dois lados do rosto
    r = A['r']
    _, hy, hz = A['c']
    L.par(L.mancha, (0.62 * r, hy - 0.72 * r, hz - 0.1 * r), (0.08 * r, 0.3 * r, 0.42 * r), 'branco', rot=(0, 0, -30))


L.principal(__file__, construir)
