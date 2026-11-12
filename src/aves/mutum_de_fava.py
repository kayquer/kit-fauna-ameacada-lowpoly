"""Mutum-de-fava macho em pé no chão: preto lustroso com topete crespo, grande carúncula vermelha redonda sobre o bico e barbela vermelha embaixo, barriga branca e cauda longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Crax globulosa'
NOME = 'Mutum-de-fava'
NOME_EN = 'Wattled curassow'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.89


def construir():
    G = M.cracideo(0.89, 'preto', ventre='branco', ventre_esc=(0.75, 0.55), pernas=dict(cor='grafite'),
                   bico=dict(cor='preto', r=0.89 * 0.58 * 0.62 * 0.05))
    M.crista(G, 'preto', comp=1.0, alt=1.0, pontas=4, el=80, frente=-0.4)
    r = G['cab_r']
    p = G['bico_base']
    L.esfera(r * 0.42, (p.x, p.y - r * 0.15, p.z + r * 0.38), 'vermelho', sub=1)   # carúncula ("fava")
    L.esfera(r * 0.3, (p.x, p.y - r * 0.05, p.z - r * 0.45), 'vermelho', sub=1)    # barbela


L.principal(__file__, construir)
