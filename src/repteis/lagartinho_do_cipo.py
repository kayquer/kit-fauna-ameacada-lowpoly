"""Lagartinho-do-cipó rente ao chão: lagartinho de dorso marrom, listra clara do olho ao ombro, faixa lateral marrom-escura salpicada de pintas amarelas e cauda longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Placosoma cipoense'
NOME = 'Lagartinho-do-cipó'
NOME_EN = 'Cipó placosoma'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    c = M.lagarto('repteis_bronze', cor_cabeca='repteis_bronze', cor_cauda='repteis_bronze', larg=0.11, alt=0.085, cab_comp=0.24,
                  cab_larg=0.1, focinho=0.45, cauda=1.6, curva=0.35, perna=0.9, olho=0.018)
    t = c['tronco']
    for ang in (18, 162):
        M.listra(t, 0.0, 1.0, ang, 0.02, 'marrom_escuro', n=5)
    for ang in (40, 140):
        M.listra(c['cabeca'], 0.3, 1.0, ang, 0.008, 'creme', n=4)
    M.pintas(t, 5, 'amarelo_ouro', 0.016, angs=(10, 25, 155, 170))
    M.listra(c['cauda'], 0.0, 0.5, 90, 0.012, 'marrom_escuro', n=4)


L.principal(__file__, construir)
