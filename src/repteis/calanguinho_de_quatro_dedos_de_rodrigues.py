"""Calanguinho-de-quatro-dedos-de-rodrigues rente à areia: lagartinho alongado de patas curtinhas, dorso pardo com listra branca de cada lado, flancos escuros e cauda vermelho-alaranjada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Procellosaurinus tetradactylus'
NOME = 'Calanguinho-de-quatro-dedos-de-rodrigues'
NOME_EN = "Rodrigues's four-toed lizard"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    c = M.lagarto('repteis_bronze', cor_cabeca='repteis_bronze', cor_cauda='repteis_coral', larg=0.09, alt=0.075, cab_comp=0.21,
                  cab_larg=0.085, focinho=0.45, cauda=1.6, curva=-0.6, perna=0.6, pes='mini', olho=0.015)
    t = c['tronco']
    for ang in (50, 130):
        M.listra(t, 0.0, 1.0, ang, 0.009, 'branco', n=5)
        M.listra(c['cabeca'], 0.3, 1.0, ang, 0.007, 'branco', n=4)
    for ang in (22, 158):
        M.listra(t, 0.0, 1.0, ang, 0.014, 'marrom_escuro', n=5)


L.principal(__file__, construir)
