"""Sapinho sentado: miúdo e atarracado, laranja-abóbora com manchas pardo-escuras no dorso, olhos pretos e membros curtos e grossos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Brachycephalus pernix'
NOME = 'Sapinho'
NOME_EN = "Pumpkin toadlet"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.015


def construir():
    A = M.sapo('anfibios_abobora', 'anfibios_abobora', iris='olho', cab=0.85, larg=1.1, alt=1.15, pernas=0.75,
               bracos=0.8, grossura=1.2, olho=0.8, postura=0.25, dedos=0.06)
    M.pintas(A, 10, 'marrom_escuro', semente=17, tam=(0.035, 0.04), ang=(45, 135))

L.principal(__file__, construir)
