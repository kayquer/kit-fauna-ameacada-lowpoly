"""Catita (Thylamys velutinus) em pé: marsupial minúsculo de dorso cinza aveludado e ventre branco, anel escuro em volta dos olhos, orelhas grandes e rosadas e cauda curta engrossada na base (reserva de gordura)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Thylamys velutinus'
NOME = 'Catita'
NOME_EN = 'Velvety fat-tailed opossum'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.17


def construir():
    info = M.roedor('cinza', comp=0.42, alt=0.1, rx=0.085, rz=0.08, ventre='branco', perna_r=0.018, cab_comp=0.19,
                    cab_r=0.068, focinho=0.5, r_focinho=0.026, cab_ang=10, nariz='pele_rosa', orelha=(0.05, 0.036),
                    orelha_cor='pele_rosa', r_olho=0.015, cauda_comp=0, cor_pe='pele_rosa', olho_pos=0.75)
    M.mascara(info['cab'], 'grafite')
    # cauda curta e grossa na base
    M.cauda(M.base_cauda(info, 0.1), 0.3, 0.032, 'cinza', ang=12, curva=-4, n=3, lados=5,
            raios=[0.032, 0.03, 0.018, 0.01])


L.principal(__file__, construir)
