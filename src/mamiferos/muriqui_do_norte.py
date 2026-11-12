"""Muriqui-do-norte de pé nas quatro patas: corpo grande bege-claro, rosto rosado salpicado de manchas escuras, membros longos e cauda preênsil comprida erguida em arco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Brachyteles hypoxanthus'
NOME = 'Muriqui-do-Norte'
NOME_EN = 'Northern muriqui'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.6


def construir():
    A = M.primata(corpo=0.48, alt=0.42, alt_q=0.39, larg=0.11, espes=0.115, barriga=1.05, cabeca=0.088,
                  esc_cab=(1, 1.08, 1), membro=0.026, cauda_comp=1.05, cauda_r=0.032, cauda_forma='prensil',
                  dorso='bege', rosto='pele_rosa', orelha_tam=0)
    # manchas escuras despigmentadas no rosto rosado
    r = A['r']
    _, hy, hz = A['c']
    sy = A['esc'][1]
    for x, z in ((0.0, -0.3), (0.38, -0.2), (-0.36, -0.28), (0.15, 0.42)):
        L.mancha((x * r, hy - 1.1 * r * sy, hz + z * r), (0.13 * r, 0.06 * r, 0.11 * r), 'mamiferos_primatas_pele_cinza')


L.principal(__file__, construir)
