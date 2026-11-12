"""Lagartinho (Leposoma baturitensis) rente ao folhiço: lagartinho minúsculo pardo-claro de escamas quilhadas, com pontinhos escuros em fileiras e lábios claros."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Leposoma baturitensis'
NOME = 'Lagartinho'
NOME_EN = 'Baturité leposoma'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.08


def construir():
    c = M.lagarto('repteis_jararaca', cor_cabeca='repteis_jararaca', cor_cauda='repteis_jararaca', larg=0.11, alt=0.085, cab_comp=0.23,
                  cab_larg=0.095, focinho=0.5, cauda=1.5, curva=-0.4, perna=0.8, olho=0.017)
    M.pintas(c['tronco'], 7, 'marrom_escuro', 0.01, angs=(35, 65, 115, 145))
    M.pintas(c['cauda'], 5, 'marrom_escuro', 0.008, angs=(60, 120), f0=0.05, f1=0.6)
    for ang in (10, 170):
        M.listra(c['cabeca'], 0.1, 0.8, ang, 0.008, 'bege', n=4)


L.principal(__file__, construir)
