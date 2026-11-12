"""Lagartinho-branco-da-areia rente à areia da praia: lagartixa quase branca, cor de areia clara, com pintinhas pardas apagadas no dorso, cabeça curta e olhos escuros."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Liolaemus lutzae'
NOME = 'Lagartinho-branco-da-areia'
NOME_EN = "Lutz's tree iguana"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.17


def construir():
    c = M.lagarto('repteis_areia_clara', larg=0.13, alt=0.08, cab_comp=0.23, cab_larg=0.11, focinho=0.5, cauda=1.35, curva=-0.3,
                  perna=1.0, erguido=0.03)
    M.pintas(c['tronco'], 6, 'repteis_areia', 0.016, angs=(40, 70, 110, 140))
    M.pintas(c['cauda'], 4, 'repteis_areia', 0.01, angs=(70, 110), f0=0.05, f1=0.5)


L.principal(__file__, construir)
