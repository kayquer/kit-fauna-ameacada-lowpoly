"""Raia-chita pousada no fundo: raia grande de disco largo e arredondado, pardo-claro coberto de pintas escuras como uma chita, com um ocelo claro de centro escuro em cada asa e cauda grossa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Atlantoraja castelnaui'
NOME = 'Raia-chita'
NOME_EN = 'Spotback skate'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.4


def construir():
    meio = M.meio_losango(1.0, 1.2, ponta_y=0.02, bojo=0.05, focinho=0.03, bojo_tras=0.05)
    d = M.disco(meio, 0.08, 'areia', anel=0.45, centro=(0, -0.05))
    d.pintas(34, 0.02, 'pardo_escuro', semente=7, so=lambda p: abs(abs(p[0]) - 0.27) + abs(p[1]) > 0.08)
    d.mancha(0.27, 0.0, (0.055, 0.055), 'pinta', par=True)
    d.mancha(0.27, 0.0, (0.03, 0.03), 'preto', dz=0.008, par=True)
    d.olhos(0.06, -0.22, 0.016)
    M.cauda_grossa(0.47, 0.6, 0.04, 'areia', dorsais=2, caudal_alt=0.025, d_alt=0.035, lados=4)


L.principal(__file__, construir)
