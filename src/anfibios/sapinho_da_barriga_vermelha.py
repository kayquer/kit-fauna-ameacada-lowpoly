"""Sapinho-da-barriga-vermelha sentado: dorso preto e granuloso com pontinhos vermelhos, faixa vermelha nos flancos, barriga, mãos e pés vermelhos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Melanophryniscus dorsalis'
NOME = 'Sapinho-da-barriga-vermelha'
NOME_EN = "Redbelly toad"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.025


def construir():
    A = M.sapo('preto', 'anfibios_vermelho', maos='anfibios_vermelho', iris='olho', larg=1.05, alt=1.05, cab=0.9,
               pernas=0.85, olho=0.8, postura=0.15)
    M.faixa(A, 6, -0.34, 0.36, 'anfibios_vermelho', larg=0.045, n=5)
    M.granulos(A, 12, 'grafite', semente=5, tam=0.018)
    M.pintas(A, 10, 'anfibios_vermelho', semente=8, tam=(0.012, 0.012), ang=(40, 140), fora=0.02)

L.principal(__file__, construir)
