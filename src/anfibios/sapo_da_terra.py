"""Sapo-da-terra agachado: corpo atarracado e cabeça larga, pele cinza-parda coberta de verrugas claras e ocres, pernas curtas e grossas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Proceratophrys moratoi'
NOME = 'Sapo-da-terra'
NOME_EN = "Morato's smooth horned frog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('anfibios_cinza_pardo', 'bege', iris='anfibios_iris', cab=1.15, larg=1.2, alt=0.95, pernas=0.85,
               bracos=0.95, grossura=1.15, postura=0.05)
    M.granulos(A, 18, 'pardo', semente=4, tam=0.022)
    M.granulos(A, 10, 'anfibios_ocre', semente=9, tam=0.016)
    # pálpebras com um tubérculo
    o, r = A['olho'], A['r_olho']
    L.par(L.mancha, (o[0], o[1] + r * 0.2, o[2] + r * 0.85), (0.018, 0.018, 0.016), 'anfibios_cinza_pardo')

L.principal(__file__, construir)
