"""Calango (Tropidurus imbituba) erguido sobre a pedra: calango cinza-escuro salpicado de pintinhas claras, colar preto atrás da cabeça e barras escuras na cauda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Tropidurus imbituba'
NOME = 'Calango'
NOME_EN = 'Imbituba lava lizard'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_calango_escuro', cor_cabeca='repteis_calango', cor_cauda='repteis_calango', erguido=0.1, cauda=1.3,
                  curva=0.2, larg=0.13, alt=0.09)
    M.pintas(c['tronco'], 7, 'cinza_claro', 0.011, angs=(30, 60, 90, 120, 150))
    for ang in (25, 155):
        M.mancha_em(c['tronco'], 0.04, ang, (0.022, 0.035, 0.012), 'preto')
    M.faixa_em(c['tronco'], 0.02, 0.03, 'preto')
    M.faixas_dorso(c['cauda'], 6, 'repteis_calango_escuro', f0=0.03, f1=0.8, larg=0.8, comp=0.4)


L.principal(__file__, construir)
