"""Tiriba-grande pousada num galho: periquito verde de coroa escura, bochechas vermelho-escuras, mancha laranja na orelha, colar azul no peito, ombro e barriga vermelhos e cauda longa avermelhada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pyrrhura cruentata'
NOME = 'Tiriba-grande'
NOME_EN = 'Ochre-marked parakeet'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    G = M.papagaio(0.30, 'verde_papagaio', cauda_frac=0.45, cabeca='marrom_escuro',
                   bico=dict(cor='grafite', mand='grafite'), olho=dict(anel='cinza_claro', anel_r=0.26),
                   asa=dict(ponta='azul', ponta_ini=0.35, faixas=[(-0.34, -0.12, 'vermelho')]),
                   cauda=dict(cor='vermelho_escuro', cor_base='verde_papagaio', frac_base=0.3))
    M.mancha_cabeca(G, 50, -15, (0.65, 0.75, 0.15), 'vermelho_escuro')      # bochechas
    M.mancha_cabeca(G, 108, 5, (0.45, 0.42, 0.14), 'laranja')               # orelha laranja
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.4, (0.42, 0.25, 0.1), 'azul')                # colar azul
    M.mancha_corpo(G, -90, -0.12, (0.5, 0.5, 0.12), 'vermelho', par=False)  # barriga vermelha
    M.olhos_por_cima(G)


L.principal(__file__, construir)
