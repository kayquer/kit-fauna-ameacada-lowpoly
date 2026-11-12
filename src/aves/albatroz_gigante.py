"""Albatroz-gigante planando de asas abertas: corpo e dorso brancos, asas longas e estreitas brancas por dentro com a metade externa e o bordo de fuga pretos, e bico rosado grande."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Diomedea exulans'
NOME = 'Albatroz-gigante'
NOME_EN = 'Wandering albatross'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.1


def construir():
    G = M.ave_voo(comp=0.8, larg=0.13, alt=0.12, env=1.55, corda=0.24, dorso='branco', cabeca='branco', cab_r=0.085,
                  bico=dict(comp=0.17, r=0.03, ang=6, curva=25, alt=1.3, cor='rosa_bico'), pulso=0.4,
                  pulso_avanco=0.05, recuo=0.5, estreita=0.8, diedro=3,
                  cauda=dict(comp=0.2, larg=0.06, ponta=0.07, forma='leque', cor='branco', cor_ponta='preto',
                             frac_ponta=0.8))
    M.faixa_asa(G, 0.55, 1.0, 0.0, 1.0, 'preto')
    M.faixa_asa(G, 0.0, 0.56, 0.72, 1.0, 'preto')


L.principal(__file__, construir)
