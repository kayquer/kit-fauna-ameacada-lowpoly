"""Cuíca-amazônica em pé: marsupial cinza com faixas pretas largas descendo dos ombros pelas patas dianteiras e listra escura no dorso, focinho rosado e cauda longa, peluda e cinza com a ponta branca."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Caluromysiops irrupta'
NOME = 'Cuíca-amazônica'
NOME_EN = 'Black-shouldered opossum'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.65


def construir():
    info = M.roedor('cinza_claro', comp=0.46, alt=0.13, rx=0.09, rz=0.088, ventre='cinza', perna_r=0.022,
                    cor_perna='preto', cab_comp=0.2, cab_r=0.07, focinho=0.5, r_focinho=0.028, cab_ang=10,
                    nariz='pele_rosa', orelha=(0.045, 0.035), orelha_cor='grafite', r_olho=0.014,
                    cauda_comp=0.62, cauda_r=0.026, cauda_cor='cinza', cauda_ponta='branco', cauda_curva=-6,
                    cor_pe='pele_rosa', olho_pos=0.75)
    # faixas pretas dos ombros às patas dianteiras e listra do dorso
    for a in (15, 165):
        L.tubo([M.na_pele(info, f, aa, 0.97)[0] for f, aa in ((0.1, a), (0.3, a + (35 if a < 90 else -35)),
                                                              (0.5, 90))],
               [(0.012, 0.03), (0.012, 0.03), (0.02, 0.01)], 'preto', lados=4)
    L.tubo([M.na_pele(info, f, 90, 0.96)[0] for f in (0.45, 0.7, 0.92)],
           [(0.022, 0.01), (0.026, 0.012), (0.018, 0.008)],
           'preto', lados=4)
    M.mascara(info['cab'], 'grafite', tam=0.8)


L.principal(__file__, construir)
