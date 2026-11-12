"""Rato-do-mato (Wilfredomys oenax) em pé: rato de pelagem macia cinza-amarronzada, focinho e bochechas ruivos, ventre claro, olhos grandes e cauda longa e fina mais comprida que o corpo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Wilfredomys oenax'
NOME = 'Rato-do-mato'
NOME_EN = "Greater Wilfred's mouse"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.33


def construir():
    M.roedor('mamiferos_gerais_cinza_rato', comp=0.46, alt=0.12, rx=0.085, rz=0.08, ventre='creme', perna_r=0.02,
             cab_comp=0.18, cab_r=0.07, focinho=0.42, cor_focinho='ferrugem', nariz='pele_rosa',
             orelha=(0.045, 0.032), orelha_cor='grafite', r_olho=0.016, cauda_comp=0.6, cauda_r=0.012,
             cauda_cor='grafite', cauda_curva=-4, cor_pe='bege')


L.principal(__file__, construir)
