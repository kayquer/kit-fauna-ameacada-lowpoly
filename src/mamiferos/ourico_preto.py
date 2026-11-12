"""Ouriço-preto em pé: porco-espinho pardo da Mata Atlântica com cerdas grossas e espinhos ondulados no dorso e na nuca, cabeça acinzentada de focinho rombudo e cauda longa e preênsil sem espinhos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Chaetomys subspinosus'
NOME = 'Ouriço-preto'
NOME_EN = 'Bristle-spined rat'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    info = M.roedor('marrom_medio', comp=0.55, alt=0.17, rx=0.12, rz=0.12, ventre='mamiferos_gerais_cinza_rato',
                    perna_r=0.03, cor_perna='marrom_escuro', cab_comp=0.2, cab_r=0.085, focinho=0.35,
                    r_focinho=0.045, cab_ang=10, nariz='focinho', cor_focinho='cinza', orelha=(0.03, 0.025),
                    orelha_cor='marrom_escuro', cauda_comp=0.5, cauda_r=0.035, cauda_cor='marrom_escuro',
                    cauda_ang=40, cauda_curva=-35, cor_pe='marrom_escuro')
    # espinhos e cerdas pardo-claras no dorso, nos flancos e na nuca
    M.espinhos(info, 34, 'mamiferos_gerais_espinho', comp=0.07, r=0.014, seed=5, f=(0.05, 0.95), angs=(15, 165))
    M.espinhos(info, 12, 'bege', comp=0.05, r=0.01, seed=9, f=(0.1, 0.9), angs=(40, 140))


L.principal(__file__, construir)
