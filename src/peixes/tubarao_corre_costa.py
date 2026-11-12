"""Tubarão-corre-costa nadando: corpo robusto cinza-bronzeado com ventre claro, focinho curto e arredondado e primeira dorsal altíssima e triangular, posta bem à frente, sobre as peitorais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus plumbeus'
NOME = 'Tubarão-corre-costa'
NOME_EN = 'Sandbar shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.4


def construir():
    est = M.estacoes(alt=0.18, larg=0.15, focinho=0.17, ponta=0.2, perfil=(0.62, 0.88, 1.0, 0.9, 0.48),
                     r_ped=0.04)
    cp = M.tubarao('bronze', est=est,
                   d1=dict(y=-0.56, base=0.32, alt=0.4, recuo=0.13),
                   d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
                   peitoral=dict(y=-0.58, env=0.36, corda=0.2, queda=20),
                   cauda=dict(sup=0.42, ang_sup=35, inf=0.2, ang_inf=55),
                   olho=(-0.86, 0.02, 30), branquias=(-0.74, 5, 0.03, 0.5))
    # crista entre as dorsais
    z, rx, rz = cp.em(0.0)
    L.cano((0, -0.22, cp.em(-0.22)[0] + cp.em(-0.22)[2] * 0.9), (0, 0.3, cp.em(0.3)[2] * 0.9), 0.008,
           M.c('bronze'), lados=3)


L.principal(__file__, construir)
