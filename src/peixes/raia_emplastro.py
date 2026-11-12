"""Raia-emplastro pousada no fundo: raia pequena de focinho pontudo e disco em losango pardo salpicado de pintas escuras e algumas claras, com cauda grossa e duas dorsais pequenas na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sympterygia acuta'
NOME = 'Raia-emplastro'
NOME_EN = 'Bignose fanskate'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.6


def construir():
    meio = M.meio_losango(1.0, 1.05, ponta_y=0.05, bojo=-0.03, focinho=0.13, bojo_tras=0.05)
    d = M.disco(meio, 0.07, 'pardo', anel=0.45, centro=(0, -0.05))
    d.pintas(22, 0.016, 'pardo_escuro', semente=4)
    d.pintas(8, 0.013, 'pinta', semente=12)
    d.olhos(0.06, -0.2, 0.015)
    M.cauda_grossa(0.47, 0.55, 0.033, 'pardo', dorsais=2, caudal_alt=0.02, d_alt=0.03, lados=4)


L.principal(__file__, construir)
