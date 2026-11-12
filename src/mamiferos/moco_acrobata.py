"""Mocó-acrobata (Kerodon acrobata) em pé: roedor sem cauda maior e mais esguio que o mocó comum, cinza uniforme com pernas mais escuras, pernas longas de escalador e focinho rombudo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Kerodon acrobata'
NOME = 'Mocó'
NOME_EN = 'Acrobat cavy'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.45


def construir():
    M.roedor('cinza', comp=0.55, alt=0.2, rx=0.1, rz=0.1, ventre='branco', perna_r=0.026,
                    cor_perna='grafite', cab_comp=0.21, cab_r=0.082, focinho=0.32, r_focinho=0.04, cab_ang=10,
                    nariz='focinho', orelha=(0.05, 0.034), orelha_cor='grafite', cauda_comp=0, cor_pe='focinho')


L.principal(__file__, construir)
