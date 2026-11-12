"""Perereca-de-bromélia erguida: dorso alaranjado, flancos amarelados, focinho curto e truncado, olhos bronze e discos adesivos nas pontas dos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Xenohyla truncata'
NOME = 'Perereca-de-bromélia'
NOME_EN = "Izecksohn's Brazilian treefrog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.04


def construir():
    A = M.sapo('anfibios_laranja_perereca', 'anfibios_creme_amarelado', iris='anfibios_iris', focinho=-0.05,
               cab=1.05, larg=0.9, pernas=1.2, bracos=1.15, postura=0.6, olho=1.05, discos='anfibios_ocre')
    M.faixa(A, 8, -0.36, 0.34, 'amarelo_claro', larg=0.05)
    M.pintas(A, 6, 'ruivo', semente=2, tam=(0.03, 0.04), ang=(60, 120))

L.principal(__file__, construir)
