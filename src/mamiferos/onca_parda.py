"""Onça-parda (puma) em pé: pelagem fulva uniforme sem pintas, cabeça pequena de focinho branco com marcas pretas no lábio, ventre claro e cauda longa de ponta escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Puma concolor'
NOME = 'Onça-parda'
NOME_EN = 'Puma'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.2


def construir():
    info = M.felino('mamiferos_gerais_puma', comp=1.15, alt=0.56, rx=0.15, rz=0.17, perna_r=0.052, cab_r=0.105,
                    cab_comp=0.25, orelha=(0.06, 0.045), cauda_comp=0.85, cauda_r=0.042, cauda_ponta='marrom_escuro',
                    cauda_ang=72, cauda_curva=-24,
                    pescoco=(0.17, 38))
    ch = info['cab']
    # marcas pretas do lábio (bigode) e dorso das orelhas escuro
    p = ch['base_focinho']
    L.par(L.mancha, (ch['rf'] * 0.75, p.y - 0.01, p.z - ch['rf'] * 0.15), (0.012, 0.025, 0.02), 'preto',
          rot=(0, 30, 0))
    # garganta e queixo brancos
    L.mancha((0, p.y + 0.02, p.z - ch['rf'] * 0.6), (0.04, 0.05, 0.02), 'branco')


L.principal(__file__, construir)
