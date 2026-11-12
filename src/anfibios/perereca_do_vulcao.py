"""Perereca-do-Vulcão erguida: perereca grande alaranjado-parda, barriga creme, olhos negros enormes e discos largos nas pontas dos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Bokermannohyla vulcaniae'
NOME = 'Perereca-do-Vulcão'
NOME_EN = "Volcano treefrog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.05


def construir():
    A = M.sapo('anfibios_laranja_perereca', 'creme_ventre', iris='olho', olho=1.35, cab=1.1, larg=0.95,
               pernas=1.2, bracos=1.2, postura=0.6, discos='anfibios_ocre', r_disco=0.028)
    M.pintas(A, 6, 'ruivo', semente=3, tam=(0.035, 0.04), ang=(55, 125))
    M.manchas_membros(A, 'ruivo', n_coxa=1)

L.principal(__file__, construir)
