"""Mutum-de-bico-vermelho macho em pé no chão: todo preto lustroso com topete crespo, base do bico e barbelas vermelhas, infracaudais brancas e cauda longa e larga."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Crax blumenbachii'
NOME = 'Mutum-de-bico-vermelho'
NOME_EN = 'Red-billed curassow'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.84


def construir():
    G = M.cracideo(0.84, 'preto', pescoco=0.84 * 0.58 * 0.62 * 0.3, pernas=dict(cor='grafite'),
                   bico=dict(cor='preto', r=0.84 * 0.58 * 0.62 * 0.05))
    M.crista(G, 'preto', comp=1.0, alt=1.0, pontas=4, el=80, frente=-0.4)  # topete crespo
    M.mancha_cabeca(G, 18, -18, (0.4, 0.45, 0.14), 'vermelho')              # base do bico vermelha
    M.mancha_cabeca(G, 0, -45, (0.35, 0.45, 0.15), 'vermelho', par=False)   # barbela
    M.mancha_corpo(G, -90, -0.36, (0.5, 0.5, 0.25), 'branco', par=False)    # infracaudais brancas
    M.mancha_corpo(G, -60, -0.38, (0.35, 0.4, 0.2), 'branco')


L.principal(__file__, construir)
