"""Cágado-de-hogei andando no chão: cágado de rio com carapaça oval, baixa e lisa cinza-escura, cabeça larga e achatada com dois barbilhões no queixo, pescoço grosso esticado e patas curtas com unhas claras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Mesoclemmys hogei'
NOME = 'Cágado-de-hogei'
NOME_EN = "Hoge's side-necked turtle"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.35


def construir():
    casco, pele = 'repteis_cagado', 'repteis_cagado_pele'
    larg, comp, alt, z0 = 0.74, 1.0, 0.22, 0.13
    # carapaça oval, baixa e lisa, com aba (borda) um pouco mais larga
    L.cupula(0.5, (0, 0.04, z0), casco, lados=12, aneis=3, escala=(larg, comp, alt / 0.5))
    L.cilindro(0.5 * larg * 1.02, 0.035, (0, 0.04, z0 - 0.03), casco, lados=12)
    # plastrão amarelado por baixo
    L.cilindro(0.5 * larg * 0.82, 0.05, (0, 0.04, z0 - 0.07), 'repteis_plastrao', lados=8)
    # pescoço grosso esticado e cabeça larga e achatada
    L.tubo([(0, -0.36, z0 + 0.02), (0, -0.52, z0 + 0.05), (0, -0.62, z0 + 0.07)], [(0.09, 0.07), (0.085, 0.065),
           (0.08, 0.06)], pele, lados=6, nome='pescoco')
    y, z = -0.72, z0 + 0.08
    M.cabeca_tartaruga(y, z, 0.1, pele, comp=1.25, larg=1.05, alt=0.62, olho=0.022)
    L.mancha((0, y - 0.01, z + 0.055), (0.07, 0.09, 0.012), casco)            # alto da cabeça mais escuro
    # dois barbilhões no queixo
    L.par(L.cano, (0.025, y - 0.06, z - 0.05), (0.03, y - 0.075, z - 0.09), 0.009, 'creme', lados=3, r2=0.003)
    # patas curtas e grossas, de pé no chão, com unhas claras
    for (x, yy, ang) in ((0.27, -0.22, -30), (0.25, 0.3, 25)):
        for s in (1, -1):
            topo = (s * x, yy, z0 - 0.02)
            pe = (s * (x + 0.07), yy + (0.04 if ang > 0 else -0.04), 0.025)
            L.cano(topo, pe, 0.06, pele, lados=5, r2=0.05)
            L.mancha((pe[0], pe[1], 0.012), (0.06, 0.07, 0.012), pele)
            for k in (-1, 0, 1):
                d = 1 if ang < 0 else -1
                L.cano((pe[0] + k * 0.025, pe[1] - 0.05 * d, 0.012), (pe[0] + k * 0.03, pe[1] - 0.085 * d, 0.004),
                       0.008, 'creme', lados=3, r2=0)
    # cauda curta
    L.cano((0, 0.48, z0 - 0.01), (0, 0.6, z0 - 0.07), 0.035, pele, lados=4, r2=0)


L.principal(__file__, construir)
