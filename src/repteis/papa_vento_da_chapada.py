"""Papa-vento-da-chapada erguido num galho imaginário: cabeça grande e alta, corpo cinza com manchas pretas e brancas como líquen, flancos vermelhos e cauda longa listrada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Enyalius erythroceneus'
NOME = 'Papa-vento-da-chapada'
NOME_EN = 'Chapada fathead anole'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.25


def construir():
    c = M.lagarto('repteis_calango', cor_cabeca='repteis_calango', cor_cauda='repteis_calango', larg=0.11, alt=0.11, cab_comp=0.3, cab_larg=0.12, cab_alt=0.1,
                  focinho=0.45, cauda=1.9, curva=0.3, erguido=0.07, perna=1.15, olho=0.024)
    t = c['tronco']
    for ang in (12, 168):
        M.mancha_em(t, 0.45, ang, (0.06, 0.18, 0.015), 'repteis_coral')
    M.pintas(t, 6, 'preto', 0.02, angs=(45, 90, 135))
    M.pintas(t, 5, 'branco', 0.013, angs=(60, 120, 90), semente=0)
    for ang in (40, 140):
        M.mancha_em(c['cabeca'], 0.6, ang, (0.02, 0.05, 0.01), 'preto')
    M.faixas_dorso(c['cauda'], 7, 'preto', f0=0.03, f1=0.85, larg=0.8, comp=0.35)


L.principal(__file__, construir)
