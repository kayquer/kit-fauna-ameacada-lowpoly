"""Peixe-serra nadando: corpo de tubarão achatado na frente, cinza-oliva de ventre claro, com o focinho prolongado numa serra longa e chata de dentes laterais, peitorais largas e duas dorsais altas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Pristis pectinata'
NOME = 'Peixe-serra'
NOME_EN = 'Smalltooth sawfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 5.5


def construir():
    est = [(-0.64, 0.0, 0.06, 0.025), (-0.55, 0.0, 0.12, 0.05), (-0.36, 0.0, 0.15, 0.09), (-0.05, 0.0, 0.12, 0.1),
           (0.3, 0.0, 0.07, 0.07), (0.62, 0.0, 0.03, 0.04)]
    cp = M.tubarao('oliva', est=est, branquias=False, anal=False,
                   d1=dict(y=-0.14, base=0.17, alt=0.17, recuo=0.07),
                   d2=dict(y=0.3, base=0.14, alt=0.14, recuo=0.06),
                   pelvica=dict(y=-0.08, env=0.12, corda=0.12, queda=10, xr=0.6, zr=-0.5),
                   peitoral=dict(y=-0.4, env=0.2, corda=0.22, queda=6, recuo=0.14, zr=-0.4),
                   cauda=dict(sup=0.34, ang_sup=30, inf=0.12, ang_inf=50, larg=0.11),
                   olho=(-0.5, 0.013, 65))
    M.serra(-0.6, 0.4, 0.075, 'oliva', z=0.0, dentes=10)


L.principal(__file__, construir)
