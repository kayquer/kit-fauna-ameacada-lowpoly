"""Veado-mão-curta em pé: o menor cervo do Brasil, castanho-avermelhado escuro, pernas curtas (as dianteiras mais curtas), dorso arqueado com o traseiro mais alto e chifres em espeto curtos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Mazama nana'
NOME = 'Veado-mão-curta'
NOME_EN = 'Brazilian dwarf brocket'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.9


def construir():
    perfil = ((0.0, 0.55, 0.6, -0.04), (0.15, 0.92, 0.92, -0.03), (0.55, 1.0, 1.0, 0.0), (0.85, 1.0, 1.0, 0.03),
              (1.0, 0.6, 0.65, 0.02))
    M.cervideo('ferrugem', ventre='bege', comp=0.7, alt=0.36, rx=0.11, rz=0.13, perna_r=0.022, cab_r=0.065,
               cab_comp=0.2, orelha=(0.07, 0.035), cor_dentro='bege', cauda_comp=0.06, cauda_cor='marrom_escuro',
               cor_perna='marrom_medio', pescoco=(0.14, 35), r_pescoco=0.05, perfil=perfil, galho='espeto',
               tam_galho=0.07)


L.principal(__file__, construir)
