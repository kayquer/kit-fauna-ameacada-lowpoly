"""Rato-da-árvore (Rhipidomys tribei) em pé: rato arborícola castanho-escuro de ventre creme, olhos grandes contornados de escuro, orelhas grandes e cauda mais longa que o corpo com pincel na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Rhipidomys tribei'
NOME = 'Rato-da-árvore'
NOME_EN = "Tribe's climbing mouse"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.32


def construir():
    info = M.roedor('castanho', comp=0.45, alt=0.12, rx=0.085, rz=0.08, ventre='creme', perna_r=0.02,
                    cab_comp=0.18, cab_r=0.072, focinho=0.4, nariz='pele_rosa', orelha=(0.058, 0.04),
                    orelha_cor='marrom_escuro', r_olho=0.016, cauda_comp=0.62, cauda_r=0.014,
                    cauda_cor='marrom_escuro', cauda_ponta='preto', pe=(0.045, 0.075, 0.015), cor_pe='bege')
    M.mascara(info['cab'], 'marrom_escuro', tam=0.8)


L.principal(__file__, construir)
