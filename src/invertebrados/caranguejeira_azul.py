"""Caranguejeira-azul em pé: aranha grande e peluda com as pernas grossas e a carapaça azul-metálicas, abdome oval escuro e arroxeado, quatro pares de pernas arqueadas com os joelhos altos, palpos curtos e quelíceras pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Pterinopelma sazimai'
NOME = 'Caranguejeira-azul'
NOME_EN = 'Brazilian blue tarantula'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.13


def construir():
    azul, pelo, preto = 'invertebrados_azul_aranha', 'invertebrados_pelo_aranha', 'invertebrados_preto_brilho'
    z = 0.16
    # cefalotórax achatado, azul, com tubérculo dos olhos
    L.tubo([(0, -0.34, z + 0.04), (0, -0.28, z + 0.07), (0, -0.12, z + 0.08), (0, 0.02, z + 0.06), (0, 0.06, z + 0.04)],
           [(0.1, 0.04), (0.16, 0.06), (0.18, 0.07), (0.15, 0.06), (0.08, 0.04)], azul, lados=8)
    L.mancha((0, -0.27, z + 0.135), (0.03, 0.03, 0.02), preto)
    # quelíceras pretas e palpos curtos
    L.par(L.cano, (0.04, -0.32, z + 0.06), (0.04, -0.42, z + 0.0), 0.035, preto, lados=4, r2=0.02)
    M.par_perna([(0.08, -0.3, z + 0.03), (0.16, -0.44, z + 0.1), (0.18, -0.54, 0.02)], 0.026, azul, lados=4)
    # pedicelo e abdome oval escuro, peludo, maior que o cefalotórax
    L.cano((0, 0.04, z + 0.05), (0, 0.1, z + 0.07), 0.04, preto, lados=4)
    L.tubo([(0, 0.08, z + 0.08), (0, 0.14, z + 0.12), (0, 0.32, z + 0.14), (0, 0.5, z + 0.1), (0, 0.56, z + 0.06)],
           [(0.1, 0.08), (0.19, 0.14), (0.21, 0.16), (0.15, 0.11), (0.05, 0.04)], pelo, lados=8)
    # quatro pares de pernas grossas, arqueadas (joelho alto) e com a ponta escura
    pernas = (
        ((0.12, -0.24), (0.36, -0.46, z + 0.24), (0.5, -0.66, 0.0)),
        ((0.15, -0.14), (0.42, -0.24, z + 0.22), (0.62, -0.3, 0.0)),
        ((0.15, -0.04), (0.42, 0.04, z + 0.2), (0.6, 0.16, 0.0)),
        ((0.12, 0.02), (0.34, 0.2, z + 0.24), (0.46, 0.46, 0.0)),
    )
    for (x0, y0), joelho, pe in pernas:
        meio = (joelho[0] + (pe[0] - joelho[0]) * 0.7, joelho[1] + (pe[1] - joelho[1]) * 0.7, joelho[2] * 0.35)
        for s in (1, -1):
            L.cano((s * x0, y0, z + 0.03), (s * joelho[0], joelho[1], joelho[2]), 0.044, azul, lados=4)
            L.cano((s * joelho[0], joelho[1], joelho[2]), (s * meio[0], meio[1], meio[2]), 0.04, azul, lados=4)
            L.cano((s * meio[0], meio[1], meio[2]), (s * pe[0], pe[1], pe[2]), 0.034, preto, lados=4, r2=0.022)


L.principal(__file__, construir)
