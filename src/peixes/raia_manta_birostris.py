"""Raia-manta-gigante planando: asas enormes e pontudas, dorso preto com duas manchas brancas em "T" nos ombros, ventre branco, lobos cefálicos para a frente e cauda curta sem ferrão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mobula birostris'
NOME = 'Raia-manta'
NOME_EN = 'Giant oceanic manta ray'
CATEGORIA = 'VU'
TAMANHO_REAL = 7.0


def construir():
    meio = M.meio_manta(0.9, 2.2, varrido=0.12, cabeca=0.12)
    d = M.disco(meio, 0.11, 'manta', curva=-0.06, centro=(0, -0.05), anel=0.45)
    # corpo central mais alto e a cabeça larga
    L.tubo([(0, -0.47, 0.0), (0, -0.3, 0.03), (0, 0.1, 0.04), (0, 0.42, 0.0)],
           [(0.13, 0.04), (0.17, 0.08), (0.15, 0.08), (0.05, 0.03)], M.c('manta'), lados=6)
    M.lobos_cefalicos(0.11, -0.46, -0.01, 0.16, 'manta')
    L.olhos((0.15, -0.4, 0.02), 0.018)
    # manchas brancas dos ombros (o "T" das mantas oceânicas)
    for s in (1, -1):
        L.mancha((s * 0.3, -0.2, 0.06), (0.15, 0.08, 0.02), M.c('ventre'), rot=(0, s * 4, s * 25))
    # dorsal pequena e cauda curta
    L.lamina([(0, 0), (0.06, 0.06), (0.1, 0.05), (0.12, 0.0)], 0.015, M.c('manta'), pos=(0, 0.36, 0.02))
    M.cauda_chicote(0.42, 0.45, 0.025, 'manta', z=0.0)


L.principal(__file__, construir)
