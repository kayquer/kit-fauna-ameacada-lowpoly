"""Tubarão-das-galápagos nadando: tubarão grande cinza-acastanhado de ventre claro, dorsal alta de ponta levemente arredondada, crista baixa entre as dorsais e margem de trás da cauda escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus galapagensis'
NOME = 'Tubarão-das-galápagos'
NOME_EN = 'Galapagos shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.7


def construir():
    est = M.estacoes(alt=0.16, larg=0.14, focinho=0.19, ponta=0.12, r_ped=0.038)
    cp = M.tubarao('cinza_escuro', est=est,
                   d1=dict(y=-0.42, base=0.3, alt=0.31, recuo=0.11, arred=True),
                   d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
                   peitoral=dict(y=-0.56, env=0.36, corda=0.2, queda=20, recuo=0.2),
                   cauda=dict(sup=0.44, ang_sup=36, inf=0.22, ang_inf=55, ponta_sup='ponta_escura', f_ponta=0.3),
                   olho=(-0.85, 0.02), branquias=(-0.72, 5, 0.033, 0.45))
    # crista interdorsal
    a, b = cp.em(-0.12), cp.em(0.3)
    L.cano((0, -0.12, a[0] + a[2] * 0.9), (0, 0.3, b[0] + b[2] * 0.9), 0.008, M.c('cinza_escuro'), lados=3)


L.principal(__file__, construir)
