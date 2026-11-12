"""Rãzinha sentada: dorso pardo-claro cor de folha seca, flancos castanho-escuros bem marcados, focinho pontudo e pernas longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Physalaemus maximus'
NOME = 'Rãzinha'
NOME_EN = "Giant dwarf frog"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.05


def construir():
    A = M.sapo('anfibios_pardo_claro', 'creme_ventre', iris='anfibios_iris', focinho=0.05, larg=0.95,
               pernas=1.2, bracos=1.05, postura=0.25)
    M.faixa(A, 2, -0.46, 0.38, 'anfibios_castanho', larg=0.075, n=5)
    M.manchas_membros(A, 'anfibios_castanho', n_coxa=1)

L.principal(__file__, construir)
