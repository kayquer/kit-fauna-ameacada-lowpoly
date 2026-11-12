"""Pardela-preta em voo de asas abertas: toda pardo-escura, quase preta, com o bico claro esverdeado de ponta curva e uma pequena mancha branca no queixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Procellaria aequinoctialis'
NOME = 'Pardela-preta'
NOME_EN = 'White-chinned petrel'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.4


def construir():
    G = M.ave_voo(comp=0.38, larg=0.07, alt=0.066, env=0.7, corda=0.13, dorso='pardo_escuro', cab_r=0.05,
                  bico=dict(comp=0.06, r=0.013, ang=4, curva=40, alt=1.3, cor='bico_claro'), pulso=0.42,
                  pulso_avanco=0.12, recuo=0.75, estreita=0.75, diedro=2,
                  cauda=dict(comp=0.11, larg=0.035, ponta=0.04, forma='cunha', cor='pardo_escuro'))
    M.mancha_cabeca(G, 0, -45, (0.45, 0.4, 0.14), 'branco', par=False)   # queixo branco


L.principal(__file__, construir)
