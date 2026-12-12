"""Estrela-gigante-caribenha deitada: estrela grossa e alta de cinco braços curtos, laranja-avermelhada, com rede de tubérculos amarelados no dorso."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Oreaster reticulatus'
NOME = 'Estrela-gigante-caribenha'
NOME_EN = 'Red cushion sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


ALT, LARG, DISCO = 0.17, 0.36, 0.42


def _no_dorso(p, lado=0.0):
    """Põe o tubérculo na pele do braço (o tubo do molde: centro e raios interpolados pela distância ao centro),
    para ele não ficar enterrado nem solto."""
    x, y, _ = p
    r = math.hypot(x, y)
    r0, r1 = DISCO * 0.4, 0.45
    if r <= r1:
        u = (r - r0) / (r1 - r0)
        cz, rx, rz = ALT * (1 - 0.2 * u), LARG * (1 - 0.38 * u), ALT * (1 - 0.25 * u)
    else:
        u = (r - r1) / (1.0 - r1)
        cz, rx, rz = ALT * (0.8 - 0.55 * u), LARG * 0.62 * (1 - u), ALT * 0.75 * (1 - u)
    off = lado * LARG * (1 - 0.75 * ((r - r0) / (1.0 - r0)))
    k = max(0.0, 1 - (off / max(rx, 1e-6)) ** 2)
    return (x, y, cz + rz * 0.88 * math.sqrt(k))


def construir():
    pos = M.estrela(5, 1.0, 'invertebrados_laranja_estrela', larg=LARG, alt=ALT, disco=DISCO, lados=6)
    tb = 'invertebrados_tuberculo'
    for i in range(5):
        for t in (0.1, 0.32, 0.54, 0.76):
            L.mancha(_no_dorso(pos(i, t)), (0.045, 0.045, 0.035), tb)
        for t in (0.2, 0.44):
            for lado in (-0.65, 0.65):
                L.mancha(_no_dorso(pos(i, t, lado), lado), (0.035, 0.035, 0.03), tb)
    L.mancha((0, 0, 0.33), (0.06, 0.06, 0.04), tb)

L.principal(__file__, construir)
