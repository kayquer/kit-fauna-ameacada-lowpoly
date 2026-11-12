"""Rato-da-árvore (Phyllomys thomasi) em pé: rato-de-espinho arborícola grande, marrom-grisalho com pelos-espinho no dorso, ventre amarelado, orelhas pequenas e cauda longa peluda escurecendo na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Phyllomys thomasi'
NOME = 'Rato-da-árvore'
NOME_EN = "Thomas's Atlantic tree-rat"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.55


def construir():
    info = M.roedor('marrom_medio', comp=0.5, alt=0.13, rx=0.1, rz=0.095, ventre='bege', perna_r=0.024,
                    cab_comp=0.19, cab_r=0.08, focinho=0.38, r_focinho=0.038, nariz='pele_rosa',
                    orelha=(0.035, 0.026), orelha_cor='marrom_escuro', cauda_comp=0.55, cauda_r=0.024,
                    cauda_cor='marrom_medio', cauda_ponta='marrom_escuro', cauda_curva=-4, cor_pe='marrom_escuro')
    # pelos-espinho mais claros no dorso
    M.espinhos(info, 16, 'pardo', comp=0.04, r=0.009, seed=4, f=(0.25, 0.9), angs=(40, 140))


L.principal(__file__, construir)
