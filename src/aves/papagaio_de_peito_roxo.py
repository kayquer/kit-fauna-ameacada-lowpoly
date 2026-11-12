"""Papagaio-de-peito-roxo pousado num galho: corpo verde com o peito cor de vinho escamado, testa vermelha, nuca azulada, bico vermelho, espelho vermelho na asa e cauda curta de ponta verde-amarelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Amazona vinacea'
NOME = 'Papagaio-de-peito-roxo'
NOME_EN = 'Vinaceous-breasted amazon'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.35


def construir():
    G = M.papagaio(0.35, 'verde_folha', cauda_frac=0.3, cauda_forma='reta', ventre='vinho', ventre_esc=(0.9, 0.72),
                   bico=dict(cor='vermelho_escuro', mand='vermelho_escuro'),
                   asa=dict(ponta='azul_escuro', ponta_ini=0.38, faixas=[(0.05, 0.32, 'vermelho')]),
                   cauda=dict(cor_ponta='verde_limao', frac_ponta=0.72))
    M.mancha_cabeca(G, 0, 22, (0.7, 0.45, 0.14), 'vermelho', par=False)     # testa e loros vermelhos
    M.mancha_cabeca(G, 25, 5, (0.4, 0.4, 0.12), 'vermelho')
    M.mancha_cabeca(G, 150, 15, (0.6, 0.6, 0.14), 'azul_celeste')           # nuca azulada
    M.mancha_cabeca(G, 180, 25, (0.6, 0.5, 0.14), 'azul_celeste', par=False)
    for s, a in ((0.12, -75), (0.0, -55), (0.18, -50), (-0.1, -80)):
        M.mancha_corpo(G, a, s, (0.22, 0.16, 0.08), 'roxo_escuro')          # escamas escuras no peito
    M.olhos_por_cima(G)


L.principal(__file__, construir)
