"""Sapinho de corpo ovalado e gordinho, roxo-acastanhado com salpicos claros, cabeça pequena e focinho pontudo de microilídeo, olhos miúdos e pernas curtas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Chiasmocleis alagoanus'
NOME = 'Sapinho'
NOME_EN = "Alagoas humming frog"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.02


def construir():
    A = M.sapo('anfibios_roxo_pardo', 'cinza', iris='olho', cab=0.72, focinho=0.05, larg=1.15, alt=1.15,
               pernas=0.85, bracos=0.9, olho=0.6, postura=0.05)
    M.pintas(A, 10, 'cinza_claro', semente=5, tam=(0.012, 0.012))

L.principal(__file__, construir)
