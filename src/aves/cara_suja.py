"""Cara-suja pousada num galho: periquito verde de cabeça marrom-escura com grande mancha clara na orelha, peito cinza escamado de branco, mancha avermelhada na barriga e cauda longa bordô."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pyrrhura griseipectus'
NOME = 'Cara-suja'
NOME_EN = 'Grey-breasted parakeet'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.22


def construir():
    G = M.papagaio(0.22, 'verde_papagaio', cauda_frac=0.45, cabeca='marrom_escuro', ventre='cinza',
                   ventre_esc=(0.9, 0.72), bico=dict(cor='grafite', mand='grafite'),
                   olho=dict(anel='cinza_claro', anel_r=0.26), asa=dict(ponta='azul', ponta_ini=0.35),
                   cauda=dict(cor='bordo', cor_base='verde_papagaio', frac_base=0.3))
    M.mancha_cabeca(G, 100, -5, (0.55, 0.5, 0.15), 'bege')                  # orelha clara grande
    for s, a in ((0.3, -70), (0.18, -55), (0.15, -85), (0.3, -45), (0.05, -65)):
        M.mancha_corpo(G, a, s, (0.24, 0.16, 0.08), 'cinza_claro')          # escamas brancas no peito cinza
    M.mancha_corpo(G, -90, -0.15, (0.4, 0.4, 0.12), 'bordo', par=False)
    M.olhos_por_cima(G)


L.principal(__file__, construir)
