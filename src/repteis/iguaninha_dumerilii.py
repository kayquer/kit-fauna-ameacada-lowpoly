"""Iguaninha (Stenocercus dumerilii) erguida: cabeça grande com coroa de escamas pontudas atrás dos olhos, crista no dorso, corpo cinza-pardo com barras escuras e cauda espinhosa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Stenocercus dumerilii'
NOME = 'Iguaninha'
NOME_EN = "Duméril's whorltail iguana"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    c = M.lagarto('repteis_calango', cor_cabeca='repteis_calango', cor_cauda='repteis_calango', larg=0.13, alt=0.1, cab_comp=0.28,
                  cab_larg=0.12, cab_alt=0.095, erguido=0.08, cauda=1.4, curva=0.25, perna=1.1, olho=0.022)
    for ang in (40, 70, 110, 140):
        M.espinhos(c['cabeca'], 0.78, 0.95, 1, 0.045, 'repteis_calango_escuro', ang=ang, raio=0.016)
    M.espinhos(c['tronco'], 0.02, 0.95, 7, 0.03, 'repteis_calango_escuro')
    M.faixas_dorso(c['tronco'], 4, 'repteis_calango_escuro', f0=0.1, f1=0.95, larg=0.6, comp=0.3, angs=(40, 140))
    M.espinhos(c['cauda'], 0.02, 0.6, 6, 0.022, 'repteis_calango_escuro')
    M.faixas_dorso(c['cauda'], 5, 'repteis_calango_escuro', f0=0.05, f1=0.75, larg=0.8, comp=0.3)


L.principal(__file__, construir)
