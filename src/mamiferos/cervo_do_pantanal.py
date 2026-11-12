"""Cervo-do-Pantanal em pé: o maior cervo da América do Sul, castanho-avermelhado com pernas pretas abaixo do joelho, focinho preto, orelhas enormes forradas de branco e galhada ramificada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Blastocerus dichotomus'
NOME = 'Cervo-do-Pantanal'
NOME_EN = 'Marsh deer'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.0


def construir():
    info = M.cervideo('mamiferos_gerais_veado', ventre='bege', comp=0.95, alt=0.68, rx=0.13, rz=0.16, perna_r=0.032,
                      cab_r=0.08, cab_comp=0.28, cor_focinho='preto', orelha=(0.14, 0.055), cauda_comp=0.13,
                      cauda_cor='marrom_escuro', cor_perna='preto', pescoco=(0.34, 52), r_pescoco=0.065,
                      galho='cervo', tam_galho=0.3)
    ch = info['cab']
    # anel branco em volta do olho
    c = ch['cranio']
    L.par(L.mancha, (ch['r'] * 0.62, c.y - 0.02, c.z + 0.03), (0.012, 0.026, 0.02), 'branco')


L.principal(__file__, construir)
