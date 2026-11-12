"""Lobo-guará em pé: canídeo ruivo de pernas muito longas e pretas, crina preta na nuca, orelhas enormes, focinho preto, garganta branca e cauda com ponta branca."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Chrysocyon brachyurus'
NOME = 'Lobo-guará'
NOME_EN = 'Maned wolf'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.45


def construir():
    info = M.canideo('mamiferos_gerais_ruivo_lobo', ventre='caramelo', comp=0.75, alt=0.72, rx=0.11, rz=0.13,
                     perna_r=0.03, cab_r=0.095, cab_comp=0.3, focinho=0.55, cor_focinho='preto',
                     orelha=(0.16, 0.055), cor_dentro='branco', cauda_comp=0.45, cauda_r=0.055, cauda_ponta='branco',
                     cauda_ang=70, cauda_curva=0, cor_perna='preto', pescoco=(0.25, 42), r_pescoco=0.07, cab_ang=15)
    # crina preta da nuca à cernelha
    L.tubo([(0, -0.5, 1.0), (0, -0.42, 0.93), (0, -0.3, 0.86)], [(0.03, 0.03), (0.05, 0.04), (0.03, 0.02)], 'preto',
           lados=4)
    # garganta branca
    p = info['cab']['nuca']
    L.mancha((0, p.y + 0.03, p.z - 0.07), (0.045, 0.05, 0.03), 'branco', rot=(40, 0, 0))


L.principal(__file__, construir)
