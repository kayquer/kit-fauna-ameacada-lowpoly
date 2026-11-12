"""Mocó (Kerodon rupestris) em pé nas pedras: roedor sem cauda parecido com um preá grande, cinza-grisalho com coxas e traseiro ferrugem, garganta branca, cabeça rombuda e pernas mais longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Kerodon rupestris'
NOME = 'Mocó'
NOME_EN = 'Rock cavy'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    info = M.roedor('mamiferos_gerais_cinza_rato', comp=0.5, alt=0.17, rx=0.105, rz=0.1, ventre='bege', perna_r=0.026,
                    cab_comp=0.2,
                    cab_r=0.085, focinho=0.3, r_focinho=0.042, cab_ang=8, nariz='focinho', orelha=(0.045, 0.032),
                    orelha_cor='grafite', cauda_comp=0, cor_pe='focinho')
    # traseiro e coxas ferrugem
    for f, a in ((0.8, 10), (0.8, 170), (0.9, 30), (0.9, 150)):
        pos, rot = M.na_pele(info, f, a, 0.98)
        L.mancha(pos, (0.045, 0.055, 0.012), 'ferrugem', rot=rot)
    # garganta branca
    n = info['cab']['nuca']
    L.mancha((0, n.y - 0.02, n.z - 0.06), (0.035, 0.045, 0.02), 'branco', rot=(30, 0, 0))


L.principal(__file__, construir)
