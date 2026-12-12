"""Grazina-de-barriga-branca pousada no chão: toda marrom-chocolate com capuz e peito marrons bem definidos e só a barriga branca, bico preto curto e grosso e patas rosadas de dedos escuros."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pterodroma incerta'
NOME = 'Grazina-de-barriga-branca'
NOME_EN = 'Atlantic petrel'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.43


def construir():
    G = M.tubinare_pousado(0.43, 'marrom_medio', ventre='branco', ventre_desl=0.3,
                           pernas=dict(cor='pele_rosa'))
    for a in (-90, -50, -20):
        M.mancha_corpo(G, a, 0.3, (0.55, 0.45, 0.07), 'marrom_medio', k=1.0)  # peito marrom (capuz até o peito)
    for s in (0.0, -0.2):
        M.mancha_corpo(G, -50, s, (0.5, 0.5, 0.07), 'branco', k=1.0)                # barriga branca


L.principal(__file__, construir)
