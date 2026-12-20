"""Preá (Cavia fulgida) em pé: preá pequeno e roliço sem cauda, pelagem alaranjada-ferrugínea brilhante, ventre claro, orelhas curtas e redondas e patas curtinhas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Cavia fulgida'
NOME = 'Preá'
NOME_EN = 'Shiny guinea pig'
CATEGORIA = 'LC'
TAMANHO_REAL = 0.25


def construir():
    perfil = ((0.0, 0.55, 0.6, -0.01), (0.15, 0.9, 0.9, 0.0), (0.55, 1.0, 1.0, 0.005), (0.85, 0.95, 0.95, 0.0),
              (1.0, 0.55, 0.55, -0.02))
    info = M.roedor('mamiferos_gerais_laranja_prea', comp=0.48, alt=0.12, rx=0.11, rz=0.1, ventre='bege',
                    perna_r=0.022, cor_perna='marrom_medio', cab_comp=0.18, cab_r=0.085, focinho=0.3,
                    r_focinho=0.042, cab_ang=10, nariz='focinho', orelha=(0.035, 0.03), orelha_cor='marrom_medio',
                    cauda_comp=0, cor_pe='marrom_escuro', perfil=perfil)
    # salpicado escuro do dorso
    M.pintas(info, 8, 'castanho', tam=(0.02, 0.03, 0.01), seed=2, angs=((50, 130),))


L.principal(__file__, construir)
