"""Tubarão-martelo-de-aba-curta nadando: tubarão-martelo pequeno com cefalofólio curto e largo em pá arqueada, de borda da frente lisa com leves entalhes, olhos nas pontas e dorso cinza."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna media'
NOME = 'Tubarão-martelo-de-aba-curta'
NOME_EN = 'Scoophead'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.5


def construir():
    M.cefalofolio('arqueado', 'cinza', esp=0.06, r_olho=0.016)
    M.tubarao('cinza', est=M.est_martelo(alt=0.135, larg=0.115), olho=False,
              d1=dict(y=-0.38, base=0.24, alt=0.23, recuo=0.1),
              d2=dict(y=0.3, base=0.09, alt=0.07, recuo=0.05),
              peitoral=dict(y=-0.6, env=0.22, corda=0.15, queda=20),
              cauda=dict(sup=0.42, ang_sup=35, inf=0.18, ang_inf=55),
              branquias=(-0.74, 5, 0.028, 0.45))


L.principal(__file__, construir)
