"""Tubarão-branco nadando: corpo robusto em torpedo, dorso cinza-ardósia com limite nítido para o ventre branco, focinho cônico, olho preto, dorsal triangular grande e cauda em meia-lua com quilha."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharodon carcharias'
NOME = 'Tubarão-branco'
NOME_EN = 'Great white shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 6.0


def construir():
    est = M.estacoes(alt=0.2, larg=0.17, focinho=0.24, perfil=(0.5, 0.85, 1.0, 0.9, 0.42), r_ped=0.045)
    cp = M.tubarao('ardosia', est=est, limiar=-0.3,
                   d1=dict(y=-0.4, base=0.32, alt=0.34, recuo=0.14),
                   d2=dict(y=0.38, base=0.06, alt=0.04, recuo=0.03),
                   anal=dict(y=0.42, base=0.06, alt=0.04, recuo=0.03),
                   peitoral=dict(y=-0.56, env=0.4, corda=0.22, queda=18),
                   cauda=dict(sup=0.42, ang_sup=55, inf=0.36, ang_inf=52, larg=0.14, garfo=0.1),
                   olho=(-0.84, 0.026, 32), branquias=(-0.72, 5, 0.04, 0.6))
    # quilha lateral no pedúnculo da cauda
    z, rx, rz = cp.em(0.55)
    L.prisma([(0, -0.12), (rx + 0.03, 0.0), (0, 0.1), (-rx - 0.03, 0.0)], 0.015, (0, 0.56, z), M.c('ardosia'),
             eixo='Z')


L.principal(__file__, construir)
