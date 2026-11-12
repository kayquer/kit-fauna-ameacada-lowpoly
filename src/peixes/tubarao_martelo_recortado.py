"""Tubarão-martelo-recortado nadando: cefalofólio estreito com a borda da frente ondulada e um entalhe no meio, olhos nas pontas do martelo, dorso cinza-oliva, dorsal alta e falcada e pontas escuras sob as peitorais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna lewini'
NOME = 'Tubarão-martelo-recortado'
NOME_EN = 'Scalloped hammerhead'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.7


def construir():
    M.cefalofolio('recortado', 'cinza')
    M.tubarao('cinza', est=M.est_martelo(), olho=False,
              d1=dict(y=-0.4, base=0.26, alt=0.3, recuo=0.12),
              d2=dict(y=0.33, base=0.08, alt=0.05, recuo=0.05),
              peitoral=dict(y=-0.58, env=0.26, corda=0.16, queda=18, ponta='ponta_escura', f_ponta=0.25),
              cauda=dict(sup=0.45, ang_sup=38, inf=0.2, ang_inf=55),
              branquias=(-0.74, 5, 0.03, 0.5))


L.principal(__file__, construir)
