"""Raposa-do-campo em pé: raposa pequena de dorso cinza grisalho, flancos e pernas amarelo-fulvos, focinho curto, orelhas grandes, mandíbula escura e cauda com listra e ponta pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Lycalopex vetulus'
NOME = 'Raposa-do-campo'
NOME_EN = 'Hoary fox'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.95


def construir():
    info = M.canideo('mamiferos_gerais_cinza_raposa', ventre='fulvo', comp=0.62, alt=0.36, rx=0.095, rz=0.11,
                     perna_r=0.025, cab_r=0.075,
                     cab_comp=0.2, focinho=0.45, r_focinho=0.035, orelha=(0.1, 0.045), cor_orelha='fulvo',
                     cor_dentro='bege', cauda_comp=0.38, cauda_r=0.055, cauda_ponta='preto', cauda_ang=45,
                     cauda_curva=8, cor_perna='fulvo', pescoco=(0.12, 40), r_pescoco=0.055, cab_ang=10,
                     cor_cabeca='fulvo', cor_pescoco='fulvo')
    # flancos amarelados abaixo do manto cinza
    L.tubo([(0, -0.24, 0.33), (0, 0.0, 0.33), (0, 0.24, 0.33)], [(0.093, 0.06), (0.1, 0.065), (0.09, 0.06)], 'fulvo',
           lados=6)
    # listra preta no dorso da cauda e mandíbula escura
    pts = info['cauda']
    L.cano(tuple(pts[0] + type(pts[0])((0, 0.02, 0.04))), tuple(pts[2] + type(pts[0])((0, 0, 0.045))), 0.012, 'preto',
           lados=4)
    ch = info['cab']
    p = ch['base_focinho']
    L.mancha((0, p.y, p.z - ch['rf'] * 0.9), (0.03, 0.05, 0.012), 'grafite')


L.principal(__file__, construir)
