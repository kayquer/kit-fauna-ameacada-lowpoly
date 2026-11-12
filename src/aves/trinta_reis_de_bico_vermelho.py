"""Trinta-réis-de-bico-vermelho em pé: branco com dorso cinza-pérola, boné preto liso, bico vermelho fino, pernas vermelhas curtas, pontas das asas acinzentadas e cauda bifurcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Sterna hirundinacea'
NOME = 'Trinta-réis-de-bico-vermelho'
NOME_EN = 'South American tern'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.42


def construir():
    G = M.trinta_reis(0.42, 'vermelho', pes_cor='vermelho', ventre='cinza_claro')


L.principal(__file__, construir)
