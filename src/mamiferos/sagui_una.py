"""Sagui-una de pé nas quatro patas: todo preto com estrias alaranjadas no dorso e na garupa, orelhas cinzentas e cauda longa caída preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Saguinus niger'
NOME = 'Sagui-una'
NOME_EN = 'Black tamarin'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.6


def construir():
    A = M.primata(corpo=0.24, alt=0.14, larg=0.066, espes=0.07, cabeca=0.066, membro=0.015, cauda_comp=0.5,
                  cauda_r=0.021, cauda_forma='pendente', dorso='preto', rosto='focinho', orelha='cinza',
                  orelha_tam=0.38)
    M.manchas_dorso(A, 'laranja', 14, (0.012, 0.034, 0.006), seed=2, y=(-0.1, 0.55))


L.principal(__file__, construir)
