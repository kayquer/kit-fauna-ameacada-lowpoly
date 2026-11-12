"""Gecko-do-campo achatado no chão: geco pequeno pardo-acinzentado escuro com salpicos claros e faixas escuras no dorso, cabeça larga e chata, olhos grandes e pontas dos dedos largas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Homonota uruguayensis'
NOME = 'Gecko-do-campo'
NOME_EN = 'Uruguay marked gecko'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.1


def construir():
    c = M.lagarto('repteis_calango_escuro', cor_cabeca='repteis_calango_escuro', cor_cauda='repteis_calango_escuro', larg=0.15, alt=0.07,
                  cab_comp=0.28, cab_larg=0.13, cab_alt=0.07, focinho=0.55, cauda=1.0, curva=0.35, perna=1.0, pes='geco',
                  olho=0.03)
    M.faixas_dorso(c['tronco'], 4, 'preto', f0=0.1, f1=0.95, larg=0.7, comp=0.3)
    M.pintas(c['tronco'], 7, 'repteis_areia', 0.012, angs=(40, 70, 110, 140))
    M.faixas_dorso(c['cauda'], 5, 'repteis_areia_escura', f0=0.05, f1=0.85, larg=0.8, comp=0.3)


L.principal(__file__, construir)
