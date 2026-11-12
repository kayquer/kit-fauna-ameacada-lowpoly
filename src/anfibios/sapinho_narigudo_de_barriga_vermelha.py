"""Sapinho-narigudo-de-barriga-vermelha sentado: focinho comprido e arrebitado, dorso pardo-oliva escuro com grânulos grandes e claros, palmas, plantas e barriga vermelhas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Melanophryniscus macrogranulosus'
NOME = 'Sapinho-narigudo-de-barriga-vermelha'
NOME_EN = "Torres redbelly toad"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('oliva_escuro', 'anfibios_vermelho', maos='anfibios_vermelho', iris='olho', focinho=0.08,
               focinho_cor='oliva_escuro', larg=1.0, alt=1.1, cab=0.9, pernas=0.9, olho=0.85, postura=0.15)
    M.granulos(A, 22, 'anfibios_cinza_pardo', semente=7, tam=0.026)
    M.pintas(A, 8, 'anfibios_vermelho', semente=21, tam=(0.025, 0.02), ang=(-8, 12), y=(-0.2, 0.32))
    M.pintas(A, 8, 'anfibios_vermelho', semente=22, tam=(0.025, 0.02), ang=(168, 188), y=(-0.2, 0.32))

L.principal(__file__, construir)
