"""Perereca cantando, erguida com o saco vocal branco inflado sob a garganta: dorso pardo-esverdeado marmorizado, focinho pontudo e discos nos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Ololygon faivovichi'
NOME = 'Perereca'
NOME_EN = "Faivovich's snouted treefrog"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('anfibios_castanho_claro', 'creme_ventre', iris='anfibios_iris', focinho=0.04, larg=0.9,
               pernas=1.2, bracos=1.1, postura=0.55, discos='anfibios_pardo_claro')
    M.pintas(A, 12, 'verde_musgo', semente=7, tam=(0.05, 0.055))
    M.pintas(A, 6, 'anfibios_castanho', semente=8, tam=(0.03, 0.03))
    cz, rx, rz = M.perfil(A, -0.4)
    L.esfera(0.13, (0, -0.46, cz - rz * 0.85), 'branco', escala=(1.05, 1.0, 0.8))

L.principal(__file__, construir)
