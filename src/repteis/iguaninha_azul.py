"""Iguaninha-azul erguida nas patas da frente: corpo verde-amarelado quadriculado de preto, garganta e flancos azuis e cauda de escamas em anéis."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Stenocercus azureus'
NOME = 'Iguaninha-azul'
NOME_EN = 'Blue whorltail iguana'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_verde_lagarto', cor_cabeca='repteis_verde_lagarto', cor_cauda='verde_oliva', larg=0.12, alt=0.09,
                  cab_comp=0.26, cab_larg=0.11, cab_alt=0.085, erguido=0.07, cauda=1.5, curva=0.3)
    t = c['tronco']
    M.pintas(t, 7, 'preto', 0.022, angs=(30, 60, 90, 120, 150), semente=0)
    M.pintas(t, 7, 'amarelo_claro', 0.02, angs=(30, 60, 90, 120, 150), semente=1)
    for ang in (8, 172):
        M.mancha_em(t, 0.35, ang, (0.04, 0.12, 0.012), 'repteis_azul_lagarto')
    M.garganta(c, 'repteis_azul_lagarto')
    M.faixas_dorso(c['cauda'], 6, 'repteis_calango_escuro', f0=0.03, f1=0.8, larg=0.8, comp=0.3)


L.principal(__file__, construir)
