"""Sapinho-verde-de-barriga-vermelha sentado: dorso verde-oliva coberto de grânulos escuros, barriga vermelha aparecendo sob os flancos e palmas e plantas vermelhas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Melanophryniscus cambaraensis'
NOME = 'Sapinho-verde-de-barriga-vermelha'
NOME_EN = "Cambara redbelly toad"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.025


def construir():
    A = M.sapo('anfibios_verde_oliva', 'anfibios_vermelho', maos='anfibios_vermelho', iris='olho', larg=1.0,
               alt=1.05, cab=0.9, pernas=0.85, olho=0.8, postura=0.1)
    M.granulos(A, 20, 'oliva_escuro', semente=3, tam=0.018)
    M.pintas(A, 6, 'anfibios_vermelho', semente=12, tam=(0.025, 0.02), ang=(-5, 15), y=(-0.2, 0.3))
    M.pintas(A, 6, 'anfibios_vermelho', semente=13, tam=(0.025, 0.02), ang=(165, 185), y=(-0.2, 0.3))

L.principal(__file__, construir)
