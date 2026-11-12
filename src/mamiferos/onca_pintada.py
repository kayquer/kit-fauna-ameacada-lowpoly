"""Onça-pintada em pé: corpo fulvo robusto com rosetas pretas, ventre claro, cabeça larga e cauda grossa curvada."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

ESPECIE = 'Panthera onca'
NOME = 'Onça-pintada'
NOME_EN = 'Jaguar'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.2


def construir():
    # tronco: do peito (-Y) aos quadris (+Y)
    L.tubo([(0, -0.62, 0.62), (0, -0.45, 0.66), (0, 0, 0.62), (0, 0.42, 0.64), (0, 0.6, 0.6)],
           [(0.1, 0.12), (0.19, 0.2), (0.18, 0.18), (0.19, 0.2), (0.1, 0.12)], 'fulvo', lados=8)
    L.tubo([(0, -0.4, 0.5), (0, 0.38, 0.5)], [(0.13, 0.06), (0.13, 0.06)], 'creme_ventre', lados=6)
    # patas grossas
    for x in (0.11, -0.11):
        L.tubo([(x, -0.42, 0.6), (x, -0.44, 0.3), (x, -0.46, 0.05)], [0.07, 0.055, 0.05], 'fulvo', lados=5)
        L.tubo([(x, 0.4, 0.62), (x, 0.48, 0.35), (x, 0.44, 0.05)], [0.08, 0.06, 0.05], 'fulvo', lados=5)
        L.caixa((0.09, 0.11, 0.05), (x, -0.48, 0), 'fulvo')
        L.caixa((0.09, 0.11, 0.05), (x, 0.42, 0), 'fulvo')
    # cabeça larga, focinho, orelhas
    L.esfera(0.15, (0, -0.74, 0.8), 'fulvo', escala=(1.05, 1.0, 0.85))
    L.esfera(0.08, (0, -0.86, 0.74), 'creme_ventre', escala=(1.1, 0.9, 0.7))
    L.esfera(0.025, (0, -0.93, 0.77), 'focinho')
    L.par(L.cone, 0.045, 0.06, (0.1, -0.7, 0.9), 'fulvo', lados=4, rot=(0, 20, 0))
    L.olhos((0.06, -0.86, 0.84), 0.018)
    # cauda grossa que cai e curva no fim
    L.tubo([(0, 0.6, 0.6), (0, 0.8, 0.5), (0, 0.95, 0.3), (0.02, 1.0, 0.14), (0.04, 0.96, 0.08)],
           [0.05, 0.045, 0.04, 0.035, 0.0], 'fulvo', lados=5)
    L.cano((0.02, 1.0, 0.16), (0.04, 0.96, 0.06), 0.037, 'preto', lados=5)
    # rosetas: manchas pretas espalhadas pelo dorso e flancos
    rnd = random.Random(7)
    for _ in range(30):
        pos, rot = L.na_superficie((0, 0.63), (0.185, 0.195), rnd.choice((rnd.uniform(5, 80), rnd.uniform(100, 175))),
                                   rnd.uniform(-0.45, 0.5))
        L.mancha(pos, (0.03, 0.035, 0.012), 'preto', rot=rot)


L.principal(__file__, construir)
