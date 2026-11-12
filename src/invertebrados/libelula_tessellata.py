"""Libélula pousada de asas abertas: corpo escuro quadriculado de pintas claras, olhos turquesa grandes e asas transparentes com estigma preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Macrothemis tessellata'
NOME = 'Libélula'
NOME_EN = 'Tessellated sylph'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.065


def construir():
    M.libelula('grafite', 'preto', 'invertebrados_turquesa_olho', comp=1.0, grosso=1.15, cor_estigma='preto',
               manchas=[(t, 'creme_ventre', 0.025) for t in (0.1, 0.25, 0.4, 0.55, 0.7)])
    L.par(L.mancha, (0.05, -0.3, 0.17), (0.012, 0.05, 0.03), 'creme_ventre', rot=(0, 0, 25))


L.principal(__file__, construir)
