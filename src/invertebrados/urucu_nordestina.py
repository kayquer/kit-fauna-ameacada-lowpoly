"""Uruçu-nordestina em pé: abelha sem ferrão robusta, cabeça e olhos pretos, tórax peludo ferrugem, abdome escuro com faixas amarelas, asas claras dobradas por cima do corpo e pernas traseiras largas de carregar pólen."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Melipona scutellaris'
NOME = 'Uruçu-nordestina'
NOME_EN = 'Uruçu stingless bee'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.012


def construir():
    preto, pelo, amarelo = 'invertebrados_preto_brilho', 'ferrugem', 'invertebrados_ocre'
    z = 0.2
    # cabeça larga com olhos grandes e mandíbulas
    L.tubo([(0, -0.62, z + 0.06), (0, -0.56, z + 0.1), (0, -0.44, z + 0.12), (0, -0.38, z + 0.1)],
           [(0.1, 0.1), (0.17, 0.16), (0.18, 0.16), (0.12, 0.11)], preto, lados=7)
    L.par(L.mancha, (0.15, -0.5, z + 0.13), (0.05, 0.09, 0.12), 'grafite', rot=(0, 0, 8))
    L.par(L.cano, (0.05, -0.58, z + 0.04), (0.02, -0.68, z - 0.04), 0.022, 'ferrugem', lados=3, r2=0)
    M.antena_cotovelo((0.05, -0.6, z + 0.16), (0.1, -0.62, z + 0.3), (0.18, -0.78, z + 0.36), 0.014, preto)
    # tórax arredondado e peludo, ferrugem
    L.tubo([(0, -0.4, z + 0.1), (0, -0.34, z + 0.16), (0, -0.16, z + 0.2), (0, -0.02, z + 0.14), (0, 0.02, z + 0.1)],
           [(0.12, 0.1), (0.2, 0.18), (0.22, 0.2), (0.18, 0.15), (0.1, 0.08)], pelo, lados=8)
    # abdome largo, escuro, com faixas amarelas
    ys = (0.0, 0.08, 0.24, 0.42, 0.52)
    L.tubo([(0, y, z + h) for y, h in zip(ys, (0.1, 0.13, 0.14, 0.1, 0.06))],
           [(0.12, 0.1), (0.21, 0.17), (0.23, 0.18), (0.17, 0.13), (0.05, 0.04)], preto, lados=8)
    for y, rx, rz, h in ((0.15, 0.225, 0.18, 0.135), (0.27, 0.225, 0.177, 0.138), (0.38, 0.19, 0.145, 0.11)):
        L.tubo([(0, y - 0.025, z + h), (0, y + 0.025, z + h)], [(rx, rz), (rx * 0.97, rz * 0.97)], amarelo, lados=8)
    # asas claras dobradas sobre o abdome
    for s in (1, -1):
        L.lamina([(0.0, 0.0), (0.2, 0.06), (0.6, 0.1), (0.74, 0.06), (0.66, 0.0), (0.12, -0.02)], 0.012,
                 'invertebrados_vidro', pos=(s * 0.03, -0.2, z + 0.355), rot=(-5, s * 84, s * 6))
    # três pares de pernas; o par traseiro tem a tíbia larga (corbícula)
    for y, dy, alc, r in ((-0.36, -0.14, 0.36, 0.018), (-0.18, 0.0, 0.42, 0.018)):
        M.par_perna([(0.08, y, z + 0.02), (alc * 0.6, y + dy * 0.4, z + 0.1), (alc, y + dy, 0.0)], r, preto,
                    lados=3)
    for s in (1, -1):
        L.cano((s * 0.08, -0.04, z + 0.02), (s * 0.3, 0.08, z + 0.12), 0.022, preto, lados=3)
        L.cano((s * 0.3, 0.08, z + 0.12), (s * 0.38, 0.3, 0.02), 0.05, preto, lados=4, r2=0.02)
        L.cano((s * 0.38, 0.3, 0.02), (s * 0.4, 0.36, 0.0), 0.016, preto, lados=3)


L.principal(__file__, construir)
