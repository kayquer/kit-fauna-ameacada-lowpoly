"""Rã sentada: corpo robusto marrom salpicado de pintinhas brancas, olhos grandes e salientes e dedos claros."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Cycloramphus faustoi'
NOME = 'Rã'
NOME_EN = "Alcatrazes button frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.045


def construir():
    A = M.sapo('marrom_medio', 'bege', maos='cinza_claro', iris='anfibios_iris', olho=1.25, larg=1.1,
               grossura=1.1, pernas=1.0, postura=0.2)
    M.pintas(A, 22, 'branco', semente=23, tam=(0.011, 0.011))
    M.pintas(A, 6, 'anfibios_marrom_noite', semente=24, tam=(0.03, 0.035), ang=(60, 120))

L.principal(__file__, construir)
