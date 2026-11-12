"""Cação-noturno nadando: tubarão esguio cinza de ventre claro, focinho longo e pontudo, olhos grandes e verdes e primeira dorsal pequena posta atrás das peitorais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus signatus'
NOME = 'Cação-noturno'
NOME_EN = 'Night shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.8


def construir():
    est = M.estacoes(alt=0.12, larg=0.11, focinho=0.3, ponta=0.0, perfil=(0.48, 0.82, 1.0, 0.9, 0.5), r_ped=0.03)
    cp = M.tubarao('cinza', est=est,
                   d1=dict(y=-0.3, base=0.2, alt=0.15, recuo=0.09),
                   d2=dict(y=0.3, base=0.07, alt=0.05, recuo=0.04),
                   peitoral=dict(y=-0.55, env=0.27, corda=0.16, queda=22),
                   cauda=dict(sup=0.4, ang_sup=34, inf=0.18, ang_inf=55),
                   olho=False, branquias=(-0.68, 5, 0.03, 0.45))
    M.olhos(cp, -0.81, 0.03, 30, cor=M.c('olho_verde'))
    pos, _ = cp.sup(-0.81, 30)
    L.olhos((pos[0] + 0.014, pos[1], pos[2] + 0.006), 0.015)   # pupila


L.principal(__file__, construir)
