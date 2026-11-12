"""Cação-cola-fina nadando: cação pequeno e esguio cinza com pintinhas brancas no dorso e nos flancos, focinho estreito e pontudo, olhos grandes e duas dorsais de tamanho parecido."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Mustelus schmitti'
NOME = 'Cação-cola-fina'
NOME_EN = 'Narrownose smooth-hound'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.8


def construir():
    est = M.estacoes(alt=0.1, larg=0.09, focinho=0.22, ponta=0.0, perfil=(0.5, 0.85, 1.0, 0.9, 0.5), r_ped=0.028)
    cp = M.tubarao('cinza', est=est,
                   d1=dict(y=-0.28, base=0.18, alt=0.13, recuo=0.08),
                   d2=dict(y=0.16, base=0.16, alt=0.11, recuo=0.07),
                   anal=dict(y=0.28, base=0.08, alt=0.05, recuo=0.04, baixo=True),
                   peitoral=dict(y=-0.58, env=0.19, corda=0.13, queda=20),
                   pelvica=dict(y=0.0, env=0.08, corda=0.08, queda=30, xr=0.5),
                   cauda=dict(sup=0.34, ang_sup=20, inf=0.09, ang_inf=50, larg=0.08, garfo=0.12),
                   olho=(-0.83, 0.024, 32), branquias=(-0.7, 5, 0.024, 0.4))
    M.pintas(cp, 22, -0.75, 0.5, 0.011, 'pinta', angs=(20, 160), semente=6)


L.principal(__file__, construir)
