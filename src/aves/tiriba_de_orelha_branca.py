"""Tiriba-de-orelha-branca pousada num galho: periquito verde de cara bordô com mancha branca na orelha, testa azul, peito escamado de bege, mancha bordô na barriga e cauda longa bordô."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pyrrhura leucotis'
NOME = 'Tiriba-de-orelha-branca'
NOME_EN = 'Maroon-faced parakeet'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.21


def construir():
    G = M.papagaio(0.21, 'verde_papagaio', cauda_frac=0.45, cabeca='marrom_medio',
                   bico=dict(cor='grafite', mand='grafite'), olho=dict(anel='cinza_claro', anel_r=0.26),
                   asa=dict(ponta='azul', ponta_ini=0.35),
                   cauda=dict(cor='bordo', cor_base='verde_papagaio', frac_base=0.3))
    M.mancha_cabeca(G, 50, -15, (0.7, 0.8, 0.15), 'bordo')                  # cara bordô
    M.mancha_cabeca(G, 105, 0, (0.38, 0.38, 0.13), 'branco')                # orelha branca
    M.mancha_cabeca(G, 0, 32, (0.65, 0.4, 0.13), 'azul', par=False)         # testa azul
    for s, a in ((0.25, -70), (0.12, -55), (0.12, -85), (0.28, -45)):
        M.mancha_corpo(G, a, s, (0.24, 0.16, 0.08), 'bege')                 # peito escamado
    M.mancha_corpo(G, -90, -0.12, (0.5, 0.5, 0.12), 'bordo', par=False)     # mancha na barriga
    M.olhos_por_cima(G)


L.principal(__file__, construir)
