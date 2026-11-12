"""Pardela-de-óculos em voo de asas abertas: toda pardo-escura com "óculos" brancos ao redor dos olhos e através da testa, e bico claro de ponta escura e curva."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Procellaria conspicillata'
NOME = 'Pardela-de-óculos'
NOME_EN = 'Spectacled petrel'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.45


def construir():
    G = M.ave_voo(comp=0.38, larg=0.07, alt=0.066, env=0.72, corda=0.13, dorso='pardo_escuro', cab_r=0.05,
                  bico=dict(comp=0.06, r=0.013, ang=4, curva=40, alt=1.3, cor='bico_claro'), pulso=0.42,
                  pulso_avanco=0.12, recuo=0.75, estreita=0.75, diedro=2, olho=dict(anel='branco', anel_r=0.5),
                  cauda=dict(comp=0.11, larg=0.035, ponta=0.04, forma='cunha', cor='pardo_escuro'))
    M.mancha_cabeca(G, 0, 28, (0.75, 0.3, 0.14), 'branco', par=False)   # faixa branca na testa
    M.mancha_cabeca(G, 30, 24, (0.45, 0.3, 0.13), 'branco')
    L.cano(tuple(G['bico_ponta'] + M.Vector((0, 0.012, 0.004))), tuple(G['bico_ponta']), 0.009, 'grafite', lados=4,
           r2=0)                                               # ponta escura do bico


L.principal(__file__, construir)
