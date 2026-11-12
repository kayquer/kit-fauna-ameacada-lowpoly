"""Maçarico-de-costas-brancas em pé (plumagem de inverno): cinza por cima com peito acinzentado e barriga branca, sobrancelha branca, bico reto muito longo, cunha branca no dorso entre as asas e pernas esverdeadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Limnodromus griseus'
NOME = 'Maçarico-de-costas-brancas'
NOME_EN = 'Short-billed dowitcher'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.28


def construir():
    G = M.limicola(0.28, 'cinza', bico_comp=0.24, bico=dict(cor='grafite'), pernas=dict(cor='verde_oliva'))
    M.mancha_cabeca(G, 52, 38, (0.3, 0.8, 0.1), 'branco')                    # sobrancelha
    for a in (-90, -55, -25):
        M.mancha_corpo(G, a, 0.32, (0.45, 0.4, 0.15), 'cinza_claro')         # peito acinzentado
    M.mancha_corpo(G, 90, -0.42, (0.4, 0.5, 0.25), 'branco', par=False, k=1.05)   # cunha branca do dorso


L.principal(__file__, construir)
