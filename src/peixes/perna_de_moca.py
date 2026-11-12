"""Perna-de-moça nadando: tubarão esguio cinza de ventre claro, focinho longo e pontudo, segunda dorsal pequena do tamanho da anal e cauda com lobo terminal grande e largo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Galeorhinus galeus'
NOME = 'Perna-de-moça'
NOME_EN = 'School shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.9


def construir():
    est = M.estacoes(alt=0.1, larg=0.095, focinho=0.27, ponta=0.0, perfil=(0.5, 0.85, 1.0, 0.88, 0.48),
                     r_ped=0.03)
    M.tubarao('cinza', est=est,
              d1=dict(y=-0.32, base=0.19, alt=0.15, recuo=0.08),
              d2=dict(y=0.27, base=0.08, alt=0.055, recuo=0.04),
              anal=dict(y=0.27, base=0.08, alt=0.055, recuo=0.04, baixo=True),
              peitoral=dict(y=-0.56, env=0.22, corda=0.14, queda=20),
              pelvica=dict(y=0.05, env=0.08, corda=0.08, queda=30, xr=0.5),
              cauda=dict(sup=0.42, ang_sup=22, inf=0.16, ang_inf=48, larg=0.17, garfo=0.15),
              olho=(-0.83, 0.02), branquias=(-0.7, 5, 0.025, 0.4))


L.principal(__file__, construir)
