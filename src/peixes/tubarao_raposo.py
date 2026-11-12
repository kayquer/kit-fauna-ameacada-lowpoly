"""Tubarão-raposo nadando: cauda enorme com o lobo superior em foice tão comprido quanto o corpo, dorso cinza-arroxeado e ventre branco, focinho curto e olho médio."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Alopias vulpinus'
NOME = 'Tubarão-raposo'
NOME_EN = 'Common thresher shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 5.7


def construir():
    est = [(-1.0, 0.0, 0.02, 0.02), (-0.93, 0.0, 0.08, 0.09), (-0.8, 0.0, 0.13, 0.15), (-0.52, 0.0, 0.16, 0.18),
           (-0.18, 0.0, 0.13, 0.15), (0.12, 0.0, 0.06, 0.07), (0.28, 0.0, 0.028, 0.035)]
    cp = M.tubarao('raposo', est=est, limiar=-0.3,
                   d1=dict(y=-0.5, base=0.22, alt=0.22, recuo=0.09),
                   d2=dict(y=0.1, base=0.04, alt=0.03, recuo=0.02),
                   anal=dict(y=0.12, base=0.04, alt=0.03, recuo=0.02, baixo=True),
                   pelvica=dict(y=-0.14, env=0.1, corda=0.09, queda=30, xr=0.5),
                   peitoral=dict(y=-0.66, env=0.38, corda=0.2, queda=20, recuo=0.26),
                   cauda=dict(y_ped=0.26, sup=1.05, ang_sup=14, inf=0.12, ang_inf=50, larg=0.11, garfo=0.08),
                   olho=(-0.87, 0.022), branquias=(-0.76, 5, 0.03, 0.45))


L.principal(__file__, construir)
