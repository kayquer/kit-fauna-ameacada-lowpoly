"""Veado-campeiro em pé: cervo de campo aberto castanho-amarelado com ventre, garganta e anel dos olhos brancos, cauda de face inferior branca e galhada de três pontas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Ozotoceros bezoarticus bezoarticus'
NOME = 'Veado-campeiro'
NOME_EN = 'Pampas deer'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.3


def construir():
    info = M.cervideo('caramelo', ventre='branco', comp=0.8, alt=0.6, rx=0.1, rz=0.13, perna_r=0.024, cab_r=0.07,
                      cab_comp=0.24, orelha=(0.11, 0.045), cauda_comp=0.12, cauda_cor='marrom_escuro',
                      cor_perna='caramelo', pescoco=(0.28, 55), r_pescoco=0.05, galho='campeiro', tam_galho=0.22)
    ch = info['cab']
    c = ch['cranio']
    L.par(L.mancha, (ch['r'] * 0.62, c.y - 0.015, c.z + 0.025), (0.01, 0.024, 0.018), 'branco')
    # garganta branca e espelho branco sob a cauda
    n = ch['nuca']
    L.mancha((0, n.y + 0.02, n.z - 0.06), (0.035, 0.045, 0.03), 'branco', rot=(40, 0, 0))
    L.mancha((0, 0.405, 0.6), (0.04, 0.02, 0.06), 'branco')


L.principal(__file__, construir)
