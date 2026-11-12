"""Cação-boca-de-velha nadando: tubarão pequeno e esguio cinza liso sem pintas, ventre claro, olhos grandes, focinho rombudo e duas dorsais grandes de tamanho parecido."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mustelus canis'
NOME = 'Cação-boca-de-velha'
NOME_EN = 'Dusky smooth-hound'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.5


def construir():
    est = M.estacoes(alt=0.11, larg=0.1, focinho=0.18, ponta=0.15, perfil=(0.6, 0.88, 1.0, 0.9, 0.5), r_ped=0.03)
    M.tubarao('cinza', est=est,
              d1=dict(y=-0.28, base=0.2, alt=0.15, recuo=0.08),
              d2=dict(y=0.16, base=0.18, alt=0.12, recuo=0.07),
              anal=dict(y=0.28, base=0.1, alt=0.06, recuo=0.04, baixo=True),
              peitoral=dict(y=-0.58, env=0.2, corda=0.14, queda=20),
              pelvica=dict(y=0.0, env=0.09, corda=0.09, queda=30, xr=0.5),
              cauda=dict(sup=0.36, ang_sup=20, inf=0.1, ang_inf=50, larg=0.09, garfo=0.12),
              olho=(-0.85, 0.024, 32), branquias=(-0.72, 5, 0.025, 0.4))


L.principal(__file__, construir)
