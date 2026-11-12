"""Cachorro-vinagre em pé: canídeo atarracado de pernas curtas, cabeça e ombros ruivos escurecendo para o traseiro marrom-escuro, orelhas pequenas e redondas e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Speothos venaticus'
NOME = 'Cachorro-vinagre'
NOME_EN = 'Bush dog'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    M.canideo('marrom_medio', ventre='marrom_escuro', comp=0.78, alt=0.28, rx=0.13, rz=0.13, perna_r=0.04,
                     cab_r=0.1, cab_comp=0.24, focinho=0.4, r_focinho=0.05, orelha=(0.06, 0.04),
                     orelha_tipo='redonda', cor_orelha='ruivo', cauda_comp=0.18, cauda_r=0.04,
                     cauda_ang=40, cor_perna='marrom_escuro', pescoco=(0.1, 25), r_pescoco=0.1,
                     cor_pescoco='ruivo', cab_ang=8, cor_cabeca='ruivo')
    # cabeça e dianteira ruivas, traseiro escuro
    L.tubo([(0, -0.38, 0.29), (0, -0.2, 0.3), (0, -0.05, 0.3)], [(0.1, 0.11), (0.135, 0.135), (0.12, 0.125)], 'ruivo',
           lados=8)
    L.tubo([(0, 0.15, 0.3), (0, 0.3, 0.3), (0, 0.4, 0.29)], [(0.135, 0.135), (0.135, 0.13), (0.08, 0.085)],
           'marrom_escuro', lados=8)


L.principal(__file__, construir)
