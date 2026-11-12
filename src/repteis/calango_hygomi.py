"""Calango (Tropidurus hygomi) erguido nas patas da frente: calanguinho da restinga cinza-pardo com barras escuras em V no dorso, cauda anelada de escuro e papo preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Tropidurus hygomi'
NOME = 'Calango'
NOME_EN = "Hygom's lava lizard"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    c = M.lagarto('repteis_calango', cor_cabeca='repteis_calango', erguido=0.06, cauda=1.4, curva=-0.25)
    M.faixas_dorso(c['tronco'], 5, 'repteis_calango_escuro', f0=0.1, f1=0.95, larg=0.7, comp=0.35)
    M.faixas_dorso(c['tronco'], 5, 'repteis_calango_escuro', f0=0.1, f1=0.95, larg=0.4, comp=0.3, angs=(35, 145))
    M.faixas_dorso(c['cauda'], 7, 'repteis_calango_escuro', f0=0.03, f1=0.85, larg=0.8, comp=0.4)
    M.garganta(c, 'preto')


L.principal(__file__, construir)
