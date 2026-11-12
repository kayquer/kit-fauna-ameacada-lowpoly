"""Rato-do-chão (Thalpomys lasiotis) em pé: camundongo pequeno e atarracado do Cerrado, pardo-grisalho com anel alaranjado em volta dos olhos e orelhas peludas ruivas, ventre claro e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Thalpomys lasiotis'
NOME = 'Rato-do-chão'
NOME_EN = 'Hairy-eared cerrado mouse'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.17


def construir():
    info = M.roedor('pardo', comp=0.46, alt=0.1, rx=0.09, rz=0.085, ventre='creme', perna_r=0.019, cab_comp=0.17,
                    cab_r=0.075, focinho=0.35, nariz='pele_rosa', orelha=(0.04, 0.03), orelha_cor='ruivo',
                    cauda_comp=0.26, cauda_r=0.012, cauda_cor='marrom_medio', cauda_curva=2, cor_pe='bege')
    M.mascara(info['cab'], 'laranja', tam=0.9)
    M.pintas(info, 10, 'marrom_medio', tam=(0.012, 0.02, 0.008), seed=6, angs=((40, 140),))


L.principal(__file__, construir)
