"""Cação-bruxa nadando: tubarão cinza-prateado salpicado de pintas pretas, cabeça larga e rombuda com sete fendas branquiais, uma única dorsal bem para trás e cauda com lobo superior comprido."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Notorynchus cepedianus'
NOME = 'Cação-bruxa'
NOME_EN = 'Broadnose sevengill shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.0


def construir():
    est = M.estacoes(alt=0.14, larg=0.16, focinho=0.13, ponta=0.45, perfil=(0.75, 0.9, 1.0, 0.85, 0.48),
                     r_ped=0.035, z_focinho=-0.01)
    cp = M.tubarao('cinza', est=est, d2=False,
                   d1=dict(y=0.1, base=0.15, alt=0.11, recuo=0.07),
                   anal=dict(y=0.16, base=0.11, alt=0.07, recuo=0.05, baixo=True),
                   pelvica=dict(y=-0.02, env=0.11, corda=0.11, queda=30, xr=0.5),
                   peitoral=dict(y=-0.6, env=0.24, corda=0.17, queda=18),
                   cauda=dict(sup=0.48, ang_sup=16, inf=0.12, ang_inf=45, larg=0.1, garfo=0.16),
                   olho=(-0.88, 0.016, 35), branquias=(-0.8, 7, 0.022, 0.42))
    M.pintas(cp, 34, -0.85, 0.55, 0.013, 'preto', angs=(15, 165), semente=11)


L.principal(__file__, construir)
