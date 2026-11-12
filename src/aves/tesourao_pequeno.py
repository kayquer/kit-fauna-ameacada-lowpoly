"""Tesourão-pequeno macho em voo: preto, menor e mais esguio que o tesourão-grande, com as manchas brancas nos flancos sob as asas, cauda em tesoura, bico cinza em gancho e bolsa vermelha na garganta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Fregata ariel'
NOME = 'Tesourão-pequeno'
NOME_EN = 'Lesser frigatebird'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.85


def construir():
    G = M.ave_voo(comp=0.42, larg=0.06, alt=0.06, env=0.92, corda=0.14, dorso='preto', cab_r=0.05,
                  bico=dict(comp=0.12, r=0.011, ang=4, curva=55, cor='cinza'), pulso=0.36, pulso_avanco=0.45, recuo=1.5,
                  estreita=0.55, diedro=3,
                  cauda=dict(comp=0.42, larg=0.025, ponta=0.1, forma='bifurcada', cor='preto'))
    M.mancha_cabeca(G, 0, -62, (0.6, 1.0, 0.33), 'vermelho', par=False)   # bolsa gular vermelha
    M.mancha_corpo(G, -15, 0.02, (0.55, 0.9, 0.35), 'branco')             # "esporas" brancas nos flancos
    M.mancha_corpo(G, 10, 0.08, (0.4, 0.6, 0.3), 'branco')


L.principal(__file__, construir)
