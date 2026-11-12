"""Papagaio-charão pousado num galho: verde escamado com testa, coroa e contorno dos olhos vermelhos, ombros vermelhos nas asas, bico claro e cauda curta de ponta verde-amarelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Amazona pretrei'
NOME = 'Papagaio-charão'
NOME_EN = 'Red-spectacled amazon'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.32


def construir():
    G = M.papagaio(0.32, 'verde_folha', cauda_frac=0.3, cauda_forma='reta', ventre='verde_papagaio',
                   bico=dict(cor='bico_claro', mand='bico_claro'),
                   asa=dict(ponta='azul_escuro', ponta_ini=0.38, faixas=[(-0.34, -0.06, 'vermelho')]),
                   cauda=dict(cor_ponta='verde_limao', frac_ponta=0.7))
    M.capuz(G, 'vermelho', dy=-0.2, dz=0.14, esc=0.97)                       # testa e coroa
    M.mancha_cabeca(G, 58, 16, (0.62, 0.72, 0.15), 'vermelho')              # "óculos" vermelhos
    for s, a in ((0.1, -60), (-0.05, -75), (0.05, 20), (-0.15, 30)):
        M.mancha_corpo(G, a, s, (0.2, 0.14, 0.07), 'verde_escuro')          # bordas escuras das penas
    M.olhos_por_cima(G)


L.principal(__file__, construir)
