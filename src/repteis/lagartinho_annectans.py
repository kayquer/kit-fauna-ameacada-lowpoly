"""Lagartinho (Leposoma annectans) rente ao folhiço: lagartinho minúsculo marrom de escamas ásperas, faixa lateral escura, ventre claro e cauda alaranjada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Leposoma annectans'
NOME = 'Lagartinho'
NOME_EN = 'Bahia leposoma'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.08


def construir():
    c = M.lagarto('marrom_medio', cor_cabeca='marrom_medio', cor_cauda='ferrugem', larg=0.11, alt=0.085, cab_comp=0.23, cab_larg=0.095,
                  focinho=0.5, cauda=1.4, curva=0.4, perna=0.8, olho=0.017)
    t = c['tronco']
    for ang in (20, 160):
        M.listra(t, 0.0, 1.0, ang, 0.013, 'marrom_escuro', n=5)
    for ang in (0, 180):
        M.listra(t, 0.05, 0.95, ang, 0.008, 'bege', n=4)


L.principal(__file__, construir)
