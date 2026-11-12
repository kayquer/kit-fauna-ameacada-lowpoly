"""Rato-da-árvore (Oligoryzomys rupestris) em pé: ratinho-do-arroz minúsculo dos campos rupestres, dorso pardo-amarelado, flancos ocre, ventre esbranquiçado, patas traseiras compridas e cauda finíssima bem mais longa que o corpo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Oligoryzomys rupestris'
NOME = 'Rato-da-árvore'
NOME_EN = 'Rupestrian pygmy rice rat'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    info = M.roedor('pardo', comp=0.4, alt=0.11, rx=0.07, rz=0.07, ventre='creme', perna_r=0.017, cab_comp=0.16,
                    cab_r=0.062, focinho=0.42, nariz='pele_rosa', orelha=(0.04, 0.03), orelha_cor='marrom_medio',
                    r_olho=0.013, cauda_comp=0.62, cauda_r=0.01, cauda_cor='marrom_medio', cauda_curva=-3,
                    pe=(0.035, 0.07, 0.012), cor_pe='bege')
    for a in (15, 165):
        L.tubo([M.na_pele(info, f, a, 0.97)[0] for f in (0.15, 0.5, 0.85)],
               [(0.008, 0.016), (0.01, 0.02), (0.008, 0.016)], 'fulvo', lados=4)


L.principal(__file__, construir)
