"""Calango (Tropidurus psammonastes) rente à areia: calango esguio cinza-esverdeado claro, salpicado de pintinhas claras, com barrinhas pardas apagadas e cauda longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Tropidurus psammonastes'
NOME = 'Calango'
NOME_EN = 'Sand lava lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_oliva_pele', cor_cabeca='repteis_oliva_pele', cor_cauda='repteis_areia_escura', larg=0.11, alt=0.08,
                  erguido=0.03, cauda=1.7, curva=0.45)
    M.pintas(c['tronco'], 7, 'repteis_areia_clara', 0.011, angs=(30, 60, 90, 120, 150))
    M.faixas_dorso(c['tronco'], 4, 'repteis_areia_escura', f0=0.15, f1=0.95, larg=0.5, comp=0.25, angs=(50, 130))


L.principal(__file__, construir)
