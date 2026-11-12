"""Veado-mateiro-pequeno em pé: veado de mata castanho-avermelhado com pescoço e cabeça acinzentados, pernas escuras, traseiro alto e chifres em espeto simples."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Mazama bororo'
NOME = 'Veado-mateiro-pequeno'
NOME_EN = 'Small red brocket'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.1


def construir():
    perfil = ((0.0, 0.55, 0.6, -0.03), (0.15, 0.92, 0.92, -0.02), (0.55, 1.0, 1.0, 0.0), (0.85, 1.0, 1.0, 0.02),
              (1.0, 0.6, 0.65, 0.01))
    M.cervideo('mamiferos_gerais_veado', ventre='bege', comp=0.75, alt=0.46, rx=0.11, rz=0.13,
                      perna_r=0.023, cab_r=0.068, cab_comp=0.22, orelha=(0.08, 0.04), cor_orelha='pardo',
                      cauda_comp=0.07, cauda_cor='mamiferos_gerais_veado', cor_perna='marrom_escuro',
                      pescoco=(0.2, 42), r_pescoco=0.05, cor_pescoco='pardo', perfil=perfil, galho='espeto',
                      tam_galho=0.09, cor_cabeca='pardo')


L.principal(__file__, construir)
