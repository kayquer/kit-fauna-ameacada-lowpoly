"""Cambeva nadando: tubarão-martelo pequeno de corpo dourado-amarelado, cefalofólio largo em malho com entalhe no meio e pontas recurvadas para trás, olhos pequenos nas pontas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna tudes'
NOME = 'Cambeva'
NOME_EN = 'Smalleye hammerhead'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.5


def construir():
    M.cefalofolio('malho', 'dourado', esp=0.055, r_olho=0.014)
    M.tubarao('dourado', est=M.est_martelo(alt=0.13, larg=0.115), olho=False,
              d1=dict(y=-0.38, base=0.24, alt=0.24, recuo=0.1),
              d2=dict(y=0.3, base=0.09, alt=0.07, recuo=0.05),
              peitoral=dict(y=-0.6, env=0.22, corda=0.15, queda=20),
              cauda=dict(sup=0.42, ang_sup=35, inf=0.18, ang_inf=55),
              branquias=(-0.74, 5, 0.028, 0.45))


L.principal(__file__, construir)
