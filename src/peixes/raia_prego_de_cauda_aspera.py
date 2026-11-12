"""Raia-prego-de-cauda-áspera pousada no fundo: disco grande em losango pardo-escuro liso com tubérculos no meio das costas, ventre claro e cauda em chicote muito longa, áspera de espinhos, com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Bathytoshia centroura'
NOME = 'Raia-prego-de-cauda-áspera'
NOME_EN = 'Roughtail stingray'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.5


def construir():
    meio = M.meio_losango(1.0, 1.15, ponta_y=-0.02, bojo=0.03, bojo_tras=0.03, pelvica=False)
    d = M.disco(meio, 0.1, 'pardo_escuro', anel=0.45, centro=(0, -0.05))
    d.olhos(0.07, -0.22, 0.016)
    M.espinhos([d.em(0, y) for y in (-0.15, -0.05, 0.05, 0.15, 0.25)], 0.025, 0.008, 'pardo')
    M.cauda_chicote(0.45, 1.4, 0.035, 'pardo_escuro', ferrao='pinta')
    # tubérculos ásperos ao longo da cauda
    pts = []
    for k in range(8):
        y = 0.6 + k * 0.1
        r = 0.035 * (1 - (y - 0.45) / 1.4 * 0.9)
        pts.append((r * 0.5 * (1 if k % 2 else -1), y, r * 0.6))
    M.espinhos(pts, 0.014, 0.005, 'pardo')


L.principal(__file__, construir)
