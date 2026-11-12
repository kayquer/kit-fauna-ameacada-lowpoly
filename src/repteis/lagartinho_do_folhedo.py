"""Lagartinho-do-folhedo rente ao chão: lagartinho alongado de patas curtas, dorso marrom com listra clara dos lados, flancos escuros e cauda grossa acinzentada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Colobodactylus dalcyanus'
NOME = 'Lagartinho-do-folhedo'
NOME_EN = "Dalcy's lizard"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.12


def construir():
    c = M.lagarto('repteis_bronze', cor_cabeca='repteis_bronze', cor_cauda='repteis_calango_escuro', larg=0.1, alt=0.08, cab_comp=0.22,
                  cab_larg=0.09, focinho=0.5, cauda=1.5, curva=-0.5, perna=0.65, pes='mini', olho=0.016)
    t = c['tronco']
    for ang in (45, 135):
        M.listra(t, 0.0, 1.0, ang, 0.008, 'bege', n=5)
    for ang in (15, 165):
        M.listra(t, 0.0, 1.0, ang, 0.014, 'marrom_escuro', n=5)


L.principal(__file__, construir)
