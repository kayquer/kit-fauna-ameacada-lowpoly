"""Garajau-real em pé: trinta-réis grande, branco com dorso cinza-pérola, boné preto com topete desgrenhado na nuca, bico laranja grosso e longo, pernas pretas curtas e cauda bifurcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Thalasseus maximus'
NOME = 'Garajau-real'
NOME_EN = 'Royal tern'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.48


def construir():
    G = M.trinta_reis(0.48, 'laranja_vivo', bico=dict(r=0.48 * 0.45 * 0.055))
    M.crista(G, 'preto', comp=1.5, alt=0.55, pontas=3, el=70, frente=0.1)   # topete da nuca


L.principal(__file__, construir)
