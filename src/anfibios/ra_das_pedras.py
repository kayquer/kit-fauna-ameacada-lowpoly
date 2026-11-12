"""Rã-das-pedras agachada: corpo achatado de rã de rocha, marmorizado de ocre-amarelado e castanho-escuro, pernas longas com barras escuras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Thoropa saxatilis'
NOME = 'Rã-das-pedras'
NOME_EN = "Rock frog"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.05


def construir():
    A = M.sapo('anfibios_ocre', 'creme_ventre', iris='anfibios_iris', larg=1.15, alt=0.75, cab=1.05, pernas=1.2,
               bracos=1.1, postura=0.0)
    M.pintas(A, 18, 'anfibios_marrom_noite', semente=11, tam=(0.045, 0.05))
    M.pintas(A, 6, 'amarelo_claro', semente=4, tam=(0.03, 0.03), ang=(50, 130))
    M.manchas_membros(A, 'anfibios_marrom_noite', tam=0.026)

L.principal(__file__, construir)
