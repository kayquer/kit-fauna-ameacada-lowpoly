"""Tubarão-limão nadando: corpo robusto pardo-amarelado (cor de limão) com ventre claro, focinho curto e rombudo e duas dorsais quase do mesmo tamanho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Negaprion brevirostris'
NOME = 'Tubarão-limão'
NOME_EN = 'Lemon shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 3.4


def construir():
    est = M.estacoes(alt=0.16, larg=0.15, focinho=0.15, ponta=0.3, perfil=(0.68, 0.9, 1.0, 0.92, 0.5),
                     r_ped=0.04)
    M.tubarao('limao', est=est,
              d1=dict(y=-0.16, base=0.24, alt=0.22, recuo=0.1),
              d2=dict(y=0.18, base=0.21, alt=0.19, recuo=0.09),
              anal=dict(y=0.26, base=0.13, alt=0.1, recuo=0.06, baixo=True),
              peitoral=dict(y=-0.55, env=0.32, corda=0.2, queda=22),
              cauda=dict(sup=0.42, ang_sup=33, inf=0.18, ang_inf=55),
              olho=(-0.87, 0.019), branquias=(-0.74, 5, 0.033, 0.45))


L.principal(__file__, construir)
