"""Tubarão-raposa nadando: tubarão-raposa de olhos enormes que sobem até o alto da cabeça, corpo pardo-arroxeado escuro e cauda com o lobo superior em foice quase do tamanho do corpo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Alopias superciliosus'
NOME = 'Tubarão-raposa'
NOME_EN = 'Bigeye thresher'
CATEGORIA = 'VU'
TAMANHO_REAL = 4.6


def construir():
    est = [(-1.0, 0.0, 0.03, 0.03), (-0.93, 0.0, 0.09, 0.1), (-0.8, 0.0, 0.14, 0.16), (-0.5, 0.0, 0.16, 0.18),
           (-0.15, 0.0, 0.13, 0.15), (0.14, 0.0, 0.06, 0.07), (0.3, 0.0, 0.028, 0.035)]
    cp = M.tubarao('pardo_escuro', est=est, limiar=-0.3,
                   d1=dict(y=-0.36, base=0.22, alt=0.2, recuo=0.09),
                   d2=dict(y=0.12, base=0.04, alt=0.03, recuo=0.02),
                   anal=dict(y=0.14, base=0.04, alt=0.03, recuo=0.02, baixo=True),
                   pelvica=dict(y=-0.1, env=0.1, corda=0.09, queda=30, xr=0.5),
                   peitoral=dict(y=-0.64, env=0.36, corda=0.2, queda=20, recuo=0.24),
                   cauda=dict(y_ped=0.28, sup=0.95, ang_sup=15, inf=0.13, ang_inf=50, larg=0.12, garfo=0.08),
                   olho=(-0.86, 0.045, 48), branquias=(-0.74, 5, 0.03, 0.45))


L.principal(__file__, construir)
