"""Calango-liso-da-restinga rente ao chão: lagarto liso e lustroso cor de bronze, de patas curtas, faixa lateral marrom-escura com listra branca embaixo e cauda grossa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Brasiliscincus caissara'
NOME = 'Calango-liso-da-restinga'
NOME_EN = 'Caiçara skink'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_bronze', cor_cabeca='repteis_bronze', cor_cauda='repteis_bronze', larg=0.11, alt=0.09, cab_comp=0.22,
                  cab_larg=0.095, focinho=0.5, cauda=1.5, curva=0.45, perna=0.75, olho=0.016)
    t = c['tronco']
    for ang in (22, 158):
        M.listra(t, 0.0, 1.0, ang, 0.018, 'marrom_escuro', n=5)
        M.listra(c['cabeca'], 0.35, 1.0, ang, 0.012, 'marrom_escuro', n=4)
    for ang in (-2, 182):
        M.listra(t, 0.0, 1.0, ang, 0.01, 'branco', n=5)
    for ang in (45, 135):
        M.listra(c['cauda'], 0.0, 0.5, ang, 0.012, 'marrom_escuro', n=4)


L.principal(__file__, construir)
