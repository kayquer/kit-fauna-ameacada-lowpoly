"""Rãzinha agachada: corpo gordinho pardo-oliva com manchas oliva-escuras, cabeça pequena e pernas curtas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Physalaemus caete'
NOME = 'Rãzinha'
NOME_EN = "Caeté dwarf frog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('pardo', 'creme_ventre', iris='anfibios_iris', cab=0.9, larg=1.12, alt=1.12, pernas=0.95,
               postura=0.1)
    M.pintas(A, 10, 'oliva_escuro', semente=16, tam=(0.04, 0.045))
    M.manchas_membros(A, 'oliva_escuro', n_coxa=1)

L.principal(__file__, construir)
