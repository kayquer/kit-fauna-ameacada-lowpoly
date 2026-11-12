"""Sapinho sentado: dorso marrom, faixa lateral castanho-escura com linha clara oblíqua abaixo, pernas marrons e barriga creme."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Allobates brunneus'
NOME = 'Sapinho'
NOME_EN = "Brown rocket frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.02


def construir():
    A = M.sapo('castanho', 'creme_ventre', iris='olho', larg=0.9, pernas=1.1, focinho=0.03, postura=0.35)
    M.faixa(A, 10, -0.48, 0.36, 'marrom_escuro', larg=0.05, n=5)
    M.faixa(A, -14, -0.2, 0.3, 'creme_ventre', larg=0.018, n=3)
    M.manchas_membros(A, 'marrom_escuro', n_coxa=1)

L.principal(__file__, construir)
