"""Cação-bagre nadando: tubarão pequeno e esguio cinza-escuro com pintas brancas nos flancos, olhos grandes, um espinho branco à frente de cada dorsal e sem nadadeira anal."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Squalus acanthias'
NOME = 'Cação-bagre'
NOME_EN = 'Spiny dogfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.6


def construir():
    est = M.estacoes(alt=0.1, larg=0.1, focinho=0.22, ponta=0.0, perfil=(0.55, 0.85, 1.0, 0.9, 0.5), r_ped=0.03)
    cp = M.tubarao('cinza_escuro', est=est, anal=False,
                   d1=dict(y=-0.3, base=0.15, alt=0.1, recuo=0.07),
                   d2=dict(y=0.2, base=0.12, alt=0.08, recuo=0.06),
                   peitoral=dict(y=-0.58, env=0.2, corda=0.14, queda=20),
                   pelvica=dict(y=0.05, env=0.08, corda=0.08, queda=30, xr=0.5),
                   cauda=dict(sup=0.34, ang_sup=28, inf=0.18, ang_inf=48, larg=0.1),
                   olho=(-0.84, 0.026, 35), branquias=(-0.72, 5, 0.025, 0.4))
    for y in (-0.31, 0.19):
        z, rx, rz = cp.em(y)
        L.cano((0, y, z + rz * 0.8), (0, y + 0.035, z + rz + 0.07), 0.007, M.c('pinta'), lados=3, r2=0)
    M.pintas(cp, 16, -0.55, 0.45, 0.016, 'pinta', angs=(15, 70), semente=4)
    M.pintas(cp, 16, -0.55, 0.45, 0.016, 'pinta', angs=(110, 165), semente=9)


L.principal(__file__, construir)
