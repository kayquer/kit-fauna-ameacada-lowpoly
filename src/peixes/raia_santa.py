"""Raia-santa pousada no fundo: raia pequena de disco em losango castanho-avermelhado com pintinhas escuras e claras, focinho curto, cauda grossa com fileira de espinhos e duas dorsais pequenas na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Rioraja agassizii'
NOME = 'Raia-santa'
NOME_EN = 'Rio skate'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.6


def construir():
    meio = M.meio_losango(1.0, 1.1, ponta_y=0.0, bojo=-0.02, focinho=0.05)
    d = M.disco(meio, 0.07, 'ferrugem', anel=0.45, centro=(0, -0.05))
    d.pintas(12, 0.02, 'pardo_escuro', semente=2)
    d.pintas(8, 0.014, 'bege', semente=8)
    d.olhos(0.06, -0.22, 0.016)
    M.cauda_grossa(0.47, 0.6, 0.035, 'ferrugem', dorsais=2, caudal_alt=0.02, d_alt=0.03, lados=4)
    M.espinhos([(0, y, 0.03 - (y - 0.5) * 0.03) for y in (0.52, 0.6, 0.68, 0.76)], 0.02, 0.006, 'bege')


L.principal(__file__, construir)
