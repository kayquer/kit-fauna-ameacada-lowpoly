"""Tubarão-touro nadando de boca entreaberta com os dentes finos à mostra: corpo pardo-claro com pintas avermelhadas na metade de trás, focinho cônico achatado e duas dorsais quase do mesmo tamanho, recuadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharias taurus'
NOME = 'Tubarão-touro'
NOME_EN = 'Sand tiger shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 3.2


def construir():
    est = M.estacoes(alt=0.16, larg=0.15, focinho=0.24, ponta=0.0, z_focinho=-0.02,
                     perfil=(0.5, 0.82, 1.0, 1.0, 0.55), r_ped=0.04)
    cp = M.tubarao('bronze', est=est,
                   d1=dict(y=-0.14, base=0.2, alt=0.17, recuo=0.08),
                   d2=dict(y=0.18, base=0.17, alt=0.15, recuo=0.07),
                   anal=dict(y=0.26, base=0.13, alt=0.09, recuo=0.05, baixo=True),
                   peitoral=dict(y=-0.56, env=0.28, corda=0.2, queda=20),
                   cauda=dict(sup=0.44, ang_sup=28, inf=0.16, ang_inf=55, larg=0.12),
                   olho=(-0.84, 0.017, 30), branquias=(-0.7, 5, 0.035, 0.45))
    M.pintas(cp, 16, -0.25, 0.5, 0.018, 'ferrugem', angs=(15, 165), semente=5)
    # boca e dentes compridos para fora
    z, rx, rz = cp.em(-0.88)
    L.mancha((0, -0.885, z - rz * 0.85), (0.05, 0.022, 0.012), M.c('fenda'))
    for i, x in enumerate((-0.036, -0.022, -0.008, 0.008, 0.022, 0.036)):
        yy = -0.9 + abs(x) * 0.6
        L.cano((x, yy, z - rz * 0.6), (x * 1.1, yy - 0.01, z - rz * 1.25), 0.005, M.c('pinta'), lados=3, r2=0)


L.principal(__file__, construir)
