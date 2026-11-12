"""Tubarão-faqueta nadando: tubarão grande e esguio cinza-bronzeado de ventre claro, primeira dorsal baixa e falcada, peitorais longas em foice, crista entre as dorsais e pontas escuras nas nadadeiras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus obscurus'
NOME = 'Tubarão-faqueta'
NOME_EN = 'Dusky shark'
CATEGORIA = 'EN'
TAMANHO_REAL = 4.0


def construir():
    est = M.estacoes(alt=0.14, larg=0.125, focinho=0.2, ponta=0.12, r_ped=0.034)
    cp = M.tubarao('bronze', est=est,
                   d1=dict(y=-0.38, base=0.27, alt=0.2, recuo=0.14),
                   d2=dict(y=0.3, base=0.08, alt=0.05, recuo=0.04),
                   peitoral=dict(y=-0.56, env=0.44, corda=0.2, queda=18, recuo=0.26, ponta='ponta_escura',
                                 f_ponta=0.2),
                   cauda=dict(sup=0.44, ang_sup=34, inf=0.2, ang_inf=55, ponta_inf='ponta_escura',
                              ponta_sup='ponta_escura', f_ponta=0.3),
                   olho=(-0.85, 0.019), branquias=(-0.72, 5, 0.033, 0.45))
    a, b = cp.em(-0.1), cp.em(0.3)
    L.cano((0, -0.1, a[0] + a[2] * 0.9), (0, 0.3, b[0] + b[2] * 0.9), 0.007, M.c('bronze'), lados=3)


L.principal(__file__, construir)
