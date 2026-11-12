"""Albatroz-real-do-norte planando de asas abertas: corpo, cabeça e cauda brancos em contraste com as asas inteiramente pretas por cima, e bico rosado com a linha de corte preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Diomedea sanfordi'
NOME = 'Albatroz-real-do-norte'
NOME_EN = 'Northern royal albatross'
CATEGORIA = 'EN'
TAMANHO_REAL = 3.0


def construir():
    G = M.ave_voo(comp=0.78, larg=0.13, alt=0.12, env=1.5, corda=0.24, dorso='branco', asa_cor='preto', cab_r=0.085,
                  bico=dict(comp=0.17, r=0.03, ang=6, curva=25, alt=1.3, cor='rosa_bico'), pulso=0.4, pulso_avanco=0.05, recuo=0.5, estreita=0.8, diedro=3,
                  cauda=dict(comp=0.2, larg=0.06, ponta=0.07, forma='leque', cor='branco'))
    L.cano(tuple(G['bico_base'] + M.Vector((0, 0.01, -0.012))), tuple(G['bico_ponta'] + M.Vector((0, 0.005, 0.0))),
           0.008, 'preto', lados=4)                            # linha de corte preta do bico
    M.mancha_cabeca(G, 60, 22, (0.32, 0.5, 0.1), 'grafite')   # pálpebra escura


L.principal(__file__, construir)
