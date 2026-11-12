"""Tubarão-martelo-grande nadando: o maior dos martelos, com cefalofólio de borda da frente quase reta (em "T") e entalhe no meio, primeira dorsal altíssima em foice e pélvicas falcadas, dorso cinza."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna mokarran'
NOME = 'Tubarão-martelo-grande'
NOME_EN = 'Great hammerhead'
CATEGORIA = 'EN'
TAMANHO_REAL = 6.0


def construir():
    M.cefalofolio('reto', 'cinza', esp=0.045)
    M.tubarao('cinza', est=M.est_martelo(alt=0.15, larg=0.13), olho=False,
              d1=dict(y=-0.46, base=0.28, alt=0.44, recuo=0.19),
              d2=dict(y=0.3, base=0.1, alt=0.09, recuo=0.06),
              anal=dict(y=0.34, base=0.1, alt=0.08, recuo=0.06, baixo=True),
              pelvica=dict(y=0.1, env=0.15, corda=0.1, queda=35, xr=0.5, zr=-0.6, recuo=0.14),
              peitoral=dict(y=-0.58, env=0.28, corda=0.16, queda=18),
              cauda=dict(sup=0.48, ang_sup=38, inf=0.22, ang_inf=55),
              branquias=(-0.74, 5, 0.03, 0.5))


L.principal(__file__, construir)
