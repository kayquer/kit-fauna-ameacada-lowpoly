"""Perereca-de-alcatrazes erguida: perereca esguia bege-acinzentada de focinho pontudo, pernas muito longas e discos nos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Ololygon alcatraz'
NOME = 'Perereca-de-alcatrazes'
NOME_EN = "Alcatrazes snouted treefrog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.025


def construir():
    A = M.sapo('anfibios_bege_perereca', 'creme_ventre', iris='anfibios_iris', focinho=0.06, larg=0.82, alt=0.9,
               pernas=1.35, bracos=1.2, grossura=0.85, postura=0.45, discos='anfibios_pardo_claro')
    M.pintas(A, 5, 'pardo', semente=6, tam=(0.025, 0.03), ang=(60, 120))

L.principal(__file__, construir)
