"""Tubarão-baleia nadando: corpo enorme cinza-azulado com pintas brancas em fileiras e faixas claras verticais, cabeça larga e achatada com a boca na ponta do focinho, olhos pequenos e cauda alta em meia-lua."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Rhincodon typus'
NOME = 'Tubarão-baleia'
NOME_EN = 'Whale shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 12.0


def construir():
    est = [(-1.0, -0.01, 0.15, 0.05), (-0.93, 0.0, 0.18, 0.1), (-0.72, 0.0, 0.2, 0.16), (-0.4, 0.0, 0.21, 0.19),
           (0.0, 0.0, 0.17, 0.17), (0.3, 0.0, 0.1, 0.1), (0.62, 0.0, 0.035, 0.045)]
    cp = M.tubarao('baleia', est=est, limiar=-0.5,
                   d1=dict(y=-0.08, base=0.26, alt=0.2, recuo=0.1),
                   d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
                   anal=dict(y=0.34, base=0.07, alt=0.05, recuo=0.04, baixo=True),
                   peitoral=dict(y=-0.58, env=0.34, corda=0.2, queda=18),
                   cauda=dict(sup=0.46, ang_sup=48, inf=0.28, ang_inf=50, larg=0.14, garfo=0.1),
                   olho=(-0.92, 0.014, 12), branquias=(-0.8, 5, 0.035, 0.55))
    # boca larga na ponta do focinho
    L.mancha((0, -1.005, -0.015), (0.11, 0.022, 0.015), M.c('fenda'), rot=(90, 0, 0))
    # padrão de tabuleiro: faixas claras verticais e pintas brancas entre elas
    for i in range(11):
        y = -0.82 + i * 0.12
        z, rx, rz = cp.em(y)
        for a in (40, 140):
            pos, rot = cp.sup(y, a)
            L.mancha(pos, (rz * 0.28, 0.008, 0.012), M.c('pinta'), rot=rot)
        for a in ((70, 110) if i % 2 else (15, 165, 90)):
            pos, rot = cp.sup(y + 0.05, a)
            L.mancha(pos, (0.016, 0.016, 0.012), M.c('pinta'), rot=rot)


L.principal(__file__, construir)
