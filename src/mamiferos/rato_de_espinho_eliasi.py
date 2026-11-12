"""Rato-de-espinho (Trinomys eliasi) em pé: rato-de-espinho da restinga, dorso castanho-avermelhado com espinhos acinzentados no traseiro, ventre branco, orelhas grandes e cauda longa bicolor com tufo na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Trinomys eliasi'
NOME = 'Rato-de-espinho'
NOME_EN = "Elias's Atlantic spiny rat"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    info = M.roedor('ferrugem', comp=0.5, alt=0.13, rx=0.09, rz=0.087, ventre='branco', perna_r=0.021,
                    cab_comp=0.2, cab_r=0.075, focinho=0.45, nariz='pele_rosa', orelha=(0.055, 0.035),
                    orelha_cor='marrom_medio', r_olho=0.015, cauda_comp=0.48, cauda_r=0.014, cauda_cor='castanho',
                    cauda_ponta='marrom_escuro', cauda_curva=-3, cor_pe='branco', pe=(0.04, 0.075, 0.014))
    M.espinhos(info, 18, 'cinza', comp=0.045, r=0.009, seed=7, f=(0.45, 0.95), angs=(25, 155))


L.principal(__file__, construir)
