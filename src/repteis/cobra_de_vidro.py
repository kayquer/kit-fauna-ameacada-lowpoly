"""Cobra-de-vidro rente ao chão: lagarto alongado como uma cobrinha, marrom-escuro quase preto e lustroso, de patas minúsculas e cauda muito longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Heterodactylus lundii'
NOME = 'Cobra-de-vidro'
NOME_EN = "Lund's lizard"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    c = M.lagarto('repteis_preto_brilho', cor_cabeca='marrom_escuro', cor_cauda='repteis_preto_brilho', larg=0.075, alt=0.065,
                  cab_comp=0.16, cab_larg=0.07, cab_alt=0.06, focinho=0.5, cauda=2.0, curva=0.6, perna=0.35, perna_r=0.02,
                  pes='mini', olho=0.014)
    for ang in (10, 170):
        M.listra(c['tronco'], 0.0, 1.0, ang, 0.008, 'marrom_medio', n=5)


L.principal(__file__, construir)
