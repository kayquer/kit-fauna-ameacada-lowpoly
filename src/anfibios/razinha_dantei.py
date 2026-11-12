"""Rãzinha sentada: dorso pardo-oliva claro, faixa castanha nos flancos, lábio claro, olhos grandes e pernas longas de rã de riacho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Crossodactylus dantei'
NOME = 'Rãzinha'
NOME_EN = "Spinythumb frog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('anfibios_pardo_claro', 'creme_ventre', iris='anfibios_iris', olho=1.15, focinho=0.03, larg=0.9,
               pernas=1.3, bracos=1.1, postura=0.3)
    M.faixa(A, 10, -0.32, 0.34, 'anfibios_castanho', larg=0.05, n=5)
    M.faixa(A, -12, -0.5, -0.26, 'creme_ventre', larg=0.025, n=3)
    M.manchas_membros(A, 'anfibios_castanho', n_coxa=1)

L.principal(__file__, construir)
