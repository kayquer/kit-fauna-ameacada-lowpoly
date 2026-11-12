"""Rato-do-mato (Euryoryzomys lamia) em pé: rato-do-arroz do Cerrado, dorso castanho-ocre uniforme, ventre acinzentado, orelhas médias e escuras e cauda do tamanho do corpo, escura em cima e clara embaixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Euryoryzomys lamia'
NOME = 'Rato-do-mato'
NOME_EN = 'Lamia rice rat'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    M.roedor('ruivo', comp=0.5, alt=0.12, rx=0.09, rz=0.085, ventre='cinza_claro', perna_r=0.021, cab_comp=0.2,
             cab_r=0.074, focinho=0.45, nariz='pele_rosa', orelha=(0.045, 0.032), orelha_cor='marrom_escuro',
             cauda_comp=0.48, cauda_r=0.013, cauda_cor='marrom_medio', cauda_curva=-4, cor_pe='bege',
             cor_perna='castanho')


L.principal(__file__, construir)
