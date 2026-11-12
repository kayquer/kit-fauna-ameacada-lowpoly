"""Raia-borboleta pousada no fundo: disco em losango muito mais largo que comprido, pardo com pintinhas claras, ventre branco e cauda curtíssima com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Gymnura altavela'
NOME = 'Raia-borboleta'
NOME_EN = 'Spiny butterfly ray'
CATEGORIA = 'CR'
TAMANHO_REAL = 4.0


def construir():
    meio = M.meio_losango(0.9, 2.0, ponta_y=0.1, bojo=0.1, bojo_tras=0.05)
    d = M.disco(meio, 0.09, 'pardo', anel=0.4, centro=(0, -0.05))
    d.pintas(26, 0.018, 'pinta', semente=3)
    d.olhos(0.06, -0.25, 0.016)
    M.cauda_chicote(0.43, 0.35, 0.025, 'pardo', ferrao='pinta')
    for y in (0.55, 0.63, 0.7):
        L.mancha((0, y, 0.0), (0.02, 0.012, 0.022), M.c('pardo_escuro'))


L.principal(__file__, construir)
