"""Pardela-de-asa-larga pousada no chão: pequena, pardo-escura por cima e branca por baixo, com as bochechas brancas, bico fino escuro de ponta curva, asas longas e patas rosadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Puffinus lherminieri'
NOME = 'Pardela-de-asa-larga'
NOME_EN = "Audubon's shearwater"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.3


def construir():
    G = M.tubinare_pousado(0.30, 'marrom_escuro', ventre='branco',
                           bico=dict(cor='grafite', r=0.3 * 0.5 * 0.035))
    M.mancha_cabeca(G, 75, -40, (0.6, 0.8, 0.14), 'branco')          # bochecha e garganta brancas
    M.mancha_cabeca(G, 0, -55, (0.6, 0.6, 0.14), 'branco', par=False)
    for s, a in ((0.25, -40), (0.05, -38), (-0.15, -45), (0.35, -70)):
        M.mancha_corpo(G, a, s, (0.6, 0.55, 0.07), 'branco', k=1.0)                # flancos e peito brancos


L.principal(__file__, construir)
