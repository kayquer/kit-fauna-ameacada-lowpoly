"""Arraia-aramaçá pousada no fundo do rio: disco quase redondo e achatado com um entalhe na frente, pardo com rendilhado de linhas claras, olhos pequenos e cauda curta e fina com ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Paratrygon aiereba'
NOME = 'Arraia-aramaçá'
NOME_EN = 'Discus ray'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.2


def construir():
    meio = M.meio_redondo(0.5, larg=1.05, n=8, entalhe=0.05)
    d = M.disco(meio, 0.06, 'pardo', anel=0.5)
    d.pintas(40, 0.012, 'areia', t=(0.15, 0.92), semente=5, alongar=2.8)
    d.olhos(0.05, -0.28, 0.011)
    M.cauda_chicote(0.48, 0.3, 0.02, 'pardo', ferrao='pinta')


L.principal(__file__, construir)
