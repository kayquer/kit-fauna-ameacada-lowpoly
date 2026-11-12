"""Catita (Thylamys macrurus) em pé: marsupial pequeno de dorso pardo-acinzentado claro e ventre branco, anel escuro em volta dos olhos, orelhas grandes e rosadas e cauda bem mais longa que o corpo, engrossada na base."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Thylamys macrurus'
NOME = 'Catita'
NOME_EN = 'Paraguayan fat-tailed opossum'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.28


def construir():
    info = M.roedor('mamiferos_gerais_cinza_rato', comp=0.42, alt=0.1, rx=0.08, rz=0.076, ventre='branco',
                    perna_r=0.017, cab_comp=0.19, cab_r=0.066, focinho=0.5, r_focinho=0.025, cab_ang=10,
                    nariz='pele_rosa', orelha=(0.05, 0.036), orelha_cor='pele_rosa', r_olho=0.015, cauda_comp=0,
                    cor_pe='pele_rosa', olho_pos=0.75)
    M.mascara(info['cab'], 'grafite')
    M.cauda(M.base_cauda(info, 0.1), 0.64, 0.026, 'mamiferos_gerais_cinza_rato', ang=10, curva=-5, n=4, lados=4,
            raios=[0.026, 0.02, 0.013, 0.01, 0.007])


L.principal(__file__, construir)
