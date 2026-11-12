"""Rato-goytacá em pé: rato-do-arroz das restingas fluminenses, dorso amarelo-alaranjado salpicado de escuro, ventre branco nítido, orelhas grandes e cauda longa, escura em cima."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Cerradomys goytaca'
NOME = 'Rato-goytacá'
NOME_EN = 'Goytaca rice rat'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    info = M.roedor('fulvo', comp=0.48, alt=0.12, rx=0.085, rz=0.08, ventre='branco', perna_r=0.02, cab_comp=0.19,
                    cab_r=0.07, focinho=0.45, nariz='pele_rosa', orelha=(0.055, 0.038), orelha_cor='caramelo',
                    cauda_comp=0.52, cauda_r=0.013, cauda_cor='castanho', cauda_curva=-4, cor_pe='branco',
                    cor_perna='caramelo')
    M.pintas(info, 10, 'castanho', tam=(0.012, 0.02, 0.008), seed=12, angs=((50, 130),))


L.principal(__file__, construir)
