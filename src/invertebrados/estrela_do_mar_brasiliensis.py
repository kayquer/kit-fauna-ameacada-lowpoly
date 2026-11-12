"""Estrela-do-mar deitada: cinco braços achatados e pontudos, dorso cinza-escuro e bordas alaranjadas com franja de espinhos marginais."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Astropecten brasiliensis'
NOME = 'Estrela-do-mar'
NOME_EN = 'Brazilian sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    larg, borda, disco = 0.13, 0.05, 0.22
    M.estrela(5, 1.0, 'grafite', larg=larg, alt=0.05, disco=disco, cor_borda='caramelo', borda=borda, lados=4)
    # franja de espinhos marginais apontando para fora
    for i in range(5):
        a = math.radians(-90 + 72 * i)
        d, perp = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        for t in (0.12, 0.3, 0.48, 0.66):
            r = disco * 0.4 + (1.0 - disco * 0.4) * t
            # meia-largura real do braço de 4 lados (cantos a 45°): 0,707 do raio interpolado
            W, r0 = larg + borda, disco * 0.4
            w = W + (0.62 * W - W) * (r - r0) / (0.45 - r0) if r < 0.45 else 0.62 * W * (1 - r) / 0.55
            w *= 0.707
            for s in (1, -1):
                p = (d[0] * r + perp[0] * w * s, d[1] * r + perp[1] * w * s, 0.03)
                q = (p[0] + perp[0] * 0.07 * s, p[1] + perp[1] * 0.07 * s, 0.035)
                L.cano(p, q, 0.014, 'laranja', lados=3, r2=0)


L.principal(__file__, construir)
