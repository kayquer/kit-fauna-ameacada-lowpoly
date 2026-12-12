"""Grazina-de-trindade (forma clara) pousada no chão: dorso e asas cinza-pardos escuros, cabeça cinza com garganta clara, peito mosqueado e barriga branca, bico preto curto e patas rosadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pterodroma arminjoniana'
NOME = 'Grazina-de-trindade'
NOME_EN = 'Trindade petrel'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.37


def construir():
    G = M.tubinare_pousado(0.37, 'grafite', cabeca='cinza', ventre='branco')
    M.mancha_cabeca(G, 0, -50, (0.6, 0.6, 0.14), 'cinza_claro', par=False)   # garganta clara
    for s in (0.05, -0.15):
        M.mancha_corpo(G, -48, s, (0.5, 0.5, 0.07), 'branco', k=1.0)                # barriga branca
    for s, a in ((0.3, -60), (0.22, -35), (0.35, -85), (0.15, -70)):
        M.mancha_corpo(G, a, s, (0.18, 0.14, 0.05), 'cinza', k=1.0)                 # peito mosqueado


L.principal(__file__, construir)
