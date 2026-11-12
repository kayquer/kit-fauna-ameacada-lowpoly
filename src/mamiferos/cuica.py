"""Cuíca (Marmosops paulensis) em pé: marsupial pequeno e esguio marrom-acinzentado, máscara escura em volta dos olhos grandes, focinho pontudo rosado, orelhas grandes e nuas e cauda longa e fina."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Marmosops paulensis'
NOME = 'Cuíca'
NOME_EN = 'Brazilian slender opossum'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    info = M.roedor('marrom_medio', comp=0.42, alt=0.11, rx=0.075, rz=0.072, ventre='creme', perna_r=0.017,
                    cab_comp=0.2, cab_r=0.064, focinho=0.55, r_focinho=0.024, cab_ang=10, nariz='pele_rosa',
                    orelha=(0.055, 0.038), orelha_cor='pele_rosa', r_olho=0.015, cauda_comp=0.62, cauda_r=0.011,
                    cauda_cor='marrom_medio', cauda_ponta='pele_rosa', cauda_curva=-5, cor_pe='pele_rosa',
                    olho_pos=0.75)
    M.mascara(info['cab'], 'marrom_escuro')


L.principal(__file__, construir)
