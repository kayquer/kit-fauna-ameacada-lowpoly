"""Tubarão-lixa nadando junto ao fundo: corpo pardo-amarelado uniforme, cabeça larga e arredondada com dois barbilhões, olhos pequenos, duas dorsais grandes e arredondadas bem para trás e cauda longa quase sem lobo inferior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Ginglymostoma cirratum'
NOME = 'Tubarão-lixa'
NOME_EN = 'Nurse shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 3.0


def construir():
    est = M.estacoes(alt=0.13, larg=0.16, focinho=0.14, ponta=0.45, perfil=(0.72, 0.9, 1.0, 0.85, 0.45),
                     r_ped=0.04, z_focinho=-0.02)
    M.tubarao('lixa', est=est, ventre='areia',
              d1=dict(y=0.0, base=0.2, alt=0.16, recuo=0.08, arred=True),
              d2=dict(y=0.27, base=0.16, alt=0.12, recuo=0.06, arred=True),
              anal=dict(y=0.32, base=0.12, alt=0.07, recuo=0.05, baixo=True),
              pelvica=dict(y=0.02, env=0.13, corda=0.13, queda=25, xr=0.6, arred=True),
              peitoral=dict(y=-0.6, env=0.24, corda=0.22, queda=12, arred=True),
              cauda=dict(sup=0.5, ang_sup=10, inf=0.08, ang_inf=60, larg=0.13, garfo=0.2, entalhe=True),
              olho=(-0.86, 0.014, 35), branquias=(-0.74, 5, 0.025, 0.35))
    # barbilhões nas narinas
    L.par(L.cano, (0.035, -0.99, -0.03), (0.045, -1.03, -0.08), 0.008, M.c('lixa'), lados=3)


L.principal(__file__, construir)
