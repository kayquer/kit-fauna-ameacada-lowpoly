"""Sapinho sentado: dorso castanho, faixa lateral negra margeada por linha creme, pernas e braços alaranjados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Allobates goianus'
NOME = 'Sapinho'
NOME_EN = "Goiás rocket frog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.02


def construir():
    A = M.sapo('anfibios_castanho', 'creme_ventre', membros='laranja_vivo', coxa='laranja_vivo', iris='olho',
               larg=0.9, pernas=1.1, bracos=1.05, focinho=0.03, postura=0.35)
    M.faixa(A, 8, -0.48, 0.36, 'anfibios_marrom_noite', larg=0.055, n=5)
    M.faixa(A, 38, -0.4, 0.34, 'anfibios_creme_amarelado', larg=0.016, n=4)

L.principal(__file__, construir)
