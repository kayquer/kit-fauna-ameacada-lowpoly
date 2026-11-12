"""Rato-do-chão (Thalpomys cerradensis) em pé: camundongo pequeno do Cerrado de dorso castanho e flancos alaranjados bem marcados, ventre branco, orelhas curtas e cauda curta bicolor."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Thalpomys cerradensis'
NOME = 'Rato-do-chão'
NOME_EN = 'Cerrado mouse'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.17


def construir():
    info = M.roedor('marrom_medio', comp=0.45, alt=0.1, rx=0.088, rz=0.083, ventre='branco', perna_r=0.019,
                    cab_comp=0.17, cab_r=0.072, focinho=0.38, nariz='pele_rosa', orelha=(0.035, 0.027),
                    orelha_cor='marrom_escuro', cauda_comp=0.28, cauda_r=0.012, cauda_cor='marrom_escuro',
                    cauda_curva=2, cor_pe='bege')
    for a in (20, 160):
        L.tubo([M.na_pele(info, f, a, 0.97)[0] for f in (0.1, 0.5, 0.88)],
               [(0.008, 0.016), (0.01, 0.022), (0.008, 0.016)], 'laranja_vivo', lados=4)


L.principal(__file__, construir)
