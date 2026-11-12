"""Perereca erguida: dorso pardo, flancos e barriga amarelo-creme, cabeça larga e achatada, olhos bronze e discos nos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Phyllodytes gyrinaethes'
NOME = 'Perereca'
NOME_EN = "Heart-tongued frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.02


def construir():
    A = M.sapo('anfibios_castanho_claro', 'anfibios_creme_amarelado', iris='anfibios_iris', cab=1.1, alt=0.85,
               larg=0.95, pernas=1.1, postura=0.5, discos='anfibios_creme_amarelado')
    M.faixa(A, 12, -0.4, 0.36, 'anfibios_creme_amarelado', larg=0.05, n=5)
    M.faixa(A, 90, -0.2, 0.25, 'anfibios_castanho', larg=0.05, n=3)

L.principal(__file__, construir)
