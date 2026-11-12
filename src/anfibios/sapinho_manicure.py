"""Sapinho-manicure sentado: corpo rechonchudo cinza-pardo com pintinhas claras, flancos mais escuros, cabeça curta e membros curtos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Holoaden bradei'
NOME = 'Sapinho-manicure'
NOME_EN = "Itatiaia highland frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.04


def construir():
    A = M.sapo('anfibios_cinza_pardo', 'cinza_claro', iris='olho', cab=0.95, larg=1.15, alt=1.15, pernas=0.85,
               bracos=0.9, olho=0.9, postura=0.15)
    M.faixa(A, -6, -0.3, 0.34, 'grafite', larg=0.05, n=4)
    M.pintas(A, 16, 'cinza_claro', semente=20, tam=(0.012, 0.012), ang=(30, 150))

L.principal(__file__, construir)
