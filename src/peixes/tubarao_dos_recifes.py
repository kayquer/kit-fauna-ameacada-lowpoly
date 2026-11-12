"""Tubarão-dos-recifes nadando: tubarão cinza de ventre claro e corpo fusiforme, com as pontas das peitorais, pélvicas, anal e do lobo inferior da cauda escurecidas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus perezi'
NOME = 'Tubarão-dos-recifes'
NOME_EN = 'Caribbean reef shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 3.0


def construir():
    est = M.estacoes(alt=0.15, larg=0.13, focinho=0.2, ponta=0.1, r_ped=0.035)
    escura = dict(ponta='ponta_escura', f_ponta=0.35)
    M.tubarao('cinza', est=est,
              d1=dict(y=-0.38, base=0.28, alt=0.26, recuo=0.12),
              d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
              anal=dict(y=0.36, base=0.09, alt=0.06, recuo=0.05, baixo=True, **escura),
              pelvica=dict(y=0.12, env=0.11, corda=0.1, queda=30, xr=0.5, zr=-0.6, **escura),
              peitoral=dict(y=-0.55, env=0.34, corda=0.2, queda=22, **escura),
              cauda=dict(sup=0.42, ang_sup=36, inf=0.21, ang_inf=55, ponta_inf='ponta_escura', f_ponta=0.5,
                         ponta_sup='ponta_escura'),
              olho=(-0.84, 0.02), branquias=(-0.72, 5, 0.033, 0.45))


L.principal(__file__, construir)
