"""Salamandra andando: corpo comprido marrom-escuro com faixa dorsal parda, salpicos claros nos flancos, cabeça larga, patinhas curtas de mãos espalmadas e cauda longa afinando."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Bolitoglossa paraensis'
NOME = 'Salamandra'
NOME_EN = "Pará climbing salamander"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    M.salamandra('castanho', 'marrom_escuro', 'pardo', pintas_cor='bege', semente=3)

L.principal(__file__, construir)
