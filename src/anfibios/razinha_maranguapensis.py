"""Rãzinha sentada: miúda e robusta, dorso castanho-escuro marmorizado de pardo-claro, pernas curtas com barras escuras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Adelophryne maranguapensis'
NOME = 'Rãzinha'
NOME_EN = "Maranguape flea frog"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.015


def construir():
    A = M.sapo('anfibios_castanho', 'pardo', iris='anfibios_iris', larg=1.05, alt=1.05, pernas=0.9, olho=1.05,
               postura=0.2)
    M.pintas(A, 12, 'anfibios_pardo_claro', semente=14, tam=(0.035, 0.03))
    M.pintas(A, 6, 'anfibios_marrom_noite', semente=15, tam=(0.03, 0.03))
    M.manchas_membros(A, 'anfibios_marrom_noite')

L.principal(__file__, construir)
