"""Albatroz-de-tristão-da-cunha planando de asas abertas: corpo branco com o dorso salpicado de pardo, asas escuras por cima com uma mancha branca no meio das coberteiras, ponta da cauda preta e bico rosado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Diomedea dabbenena'
NOME = 'Albatroz-de-tristão-da-cunha'
NOME_EN = 'Tristan albatross'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.9


def construir():
    G = M.ave_voo(comp=0.74, larg=0.12, alt=0.115, env=1.45, corda=0.23, dorso='branco', asa_cor='marrom_escuro',
                  cab_r=0.08, bico=dict(comp=0.17, r=0.03, ang=6, curva=25, alt=1.3, cor='rosa_bico'), pulso=0.4, pulso_avanco=0.05, recuo=0.5, estreita=0.8, diedro=3,
                  cauda=dict(comp=0.19, larg=0.055, ponta=0.065, forma='leque', cor='branco', cor_ponta='preto',
                             frac_ponta=0.7))
    M.faixa_asa(G, 0.1, 0.4, 0.15, 0.55, 'branco')           # mancha branca nas coberteiras
    for s in (0.25, 0.1, -0.05, -0.2):
        M.mancha_corpo(G, 90, s, (0.25, 0.12, 0.1), 'pardo', par=False, k=1.0)
        M.mancha_corpo(G, 55, s + 0.07, (0.2, 0.1, 0.1), 'pardo', k=1.0)


L.principal(__file__, construir)
