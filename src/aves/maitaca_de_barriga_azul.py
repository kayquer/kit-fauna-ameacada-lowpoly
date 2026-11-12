"""Maitaca-de-barriga-azul pousada num galho: dorso e asas verdes, cabeça, peito e barriga azuis, anel claro no olho, bico escuro com mancha vermelha na base e vermelho sob a cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pionus reichenowi'
NOME = 'Maitaca-de-barriga-azul'
NOME_EN = 'Blue-bellied parrot'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.27


def construir():
    G = M.papagaio(0.27, 'verde_folha', cauda_frac=0.3, cauda_forma='reta', cabeca='azul', ventre='azul_violeta',
                   ventre_esc=(0.92, 0.75), bico=dict(cor='grafite', mand='grafite'),
                   olho=dict(anel='cinza_claro', anel_r=0.3), asa=dict(ponta='azul_escuro', ponta_ini=0.35),
                   cauda=dict(cor_ponta='azul_escuro', frac_ponta=0.75))
    M.mancha_cabeca(G, 22, -12, (0.3, 0.28, 0.12), 'vermelho')             # mancha vermelha na base do bico
    M.mancha_corpo(G, -90, -0.45, (0.5, 0.6, 0.25), 'vermelho', par=False)  # infracaudais vermelhas
    M.olhos_por_cima(G)


L.principal(__file__, construir)
