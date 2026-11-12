"""Libélula-aeshnídea pousada de asas abertas: grande, tórax verde com listras pretas, olhos verde-azulados e abdome longo preto com pares de pintas verde-amareladas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Castoraeschna januaria'
NOME = 'Libélula'
NOME_EN = 'Januaria darner'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def construir():
    vd = 'invertebrados_verde_odonata'
    M.libelula(vd, 'preto', 'turquesa', comp=1.45,
               manchas=[(t, vd, 0.03) for t in (0.12, 0.25, 0.38, 0.51, 0.64, 0.77, 0.9)])
    # listras pretas no tórax
    L.par(L.mancha, (0.05, -0.32, 0.17), (0.012, 0.06, 0.03), 'preto', rot=(0, 0, 25))


L.principal(__file__, construir)
