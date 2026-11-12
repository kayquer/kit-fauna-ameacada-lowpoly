"""Tatu-bola em pé na ponta das patas: tatu pequeno de carapaça alta e arredondada amarelo-amarronzada, com três cintas móveis no meio, escudo na cabeça, orelhas destacadas e cauda curta e grossa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Tolypeutes tricinctus'
NOME = 'Tatu-bola'
NOME_EN = 'Brazilian three-banded armadillo'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.35


def construir():
    zc = 0.3
    ys = [-0.3, -0.24, -0.08, 0.08, 0.24, 0.3]
    rs = [(0.14, 0.12), (0.24, 0.24), (0.27, 0.28), (0.27, 0.28), (0.24, 0.24), (0.14, 0.12)]
    L.tubo([(0, y, zc) for y in ys], rs, 'mamiferos_gerais_casco_claro', lados=8)
    # três cintas móveis (o "tricinctus")
    for y in (-0.08, 0.0, 0.08):
        L.tubo([(0, y - 0.015, zc), (0, y + 0.015, zc)], [(0.28, 0.29), (0.28, 0.29)], 'mamiferos_gerais_casco_tatu',
               lados=8, pontas=False)
    # rosetas do escudo (padrão de placas)
    for y in (-0.2, 0.2):
        for ang in (30, 70, 110, 150):
            pos, rot = L.na_superficie((0, zc), (0.24, 0.245), ang, y)
            L.mancha(pos, (0.035, 0.03, 0.008), 'mamiferos_gerais_casco_tatu', rot=rot)
    # cabeça com escudo, orelhas e focinho
    ch = M.cabeca((0, -0.28, zc - 0.02), 0.22, 0.08, 'bege', ang=30, focinho=0.45, r_focinho=0.035,
                  nariz='focinho', r_olho=0.012, olho_pos=0.3)
    c = ch['cranio']
    L.mancha((0, c.y - 0.02, c.z + 0.065), (0.06, 0.07, 0.025), 'mamiferos_gerais_casco_tatu', rot=(-30, 0, 0))
    M.orelhas((0.05, c.y + 0.03, c.z + 0.05), 0.07, 0.035, 'cinza_claro', inclina=25)
    # patas: dianteiras com garras, traseiras de casquinho
    for sx in (1, -1):
        L.tubo([(0.12 * sx, -0.16, zc - 0.1), (0.13 * sx, -0.18, 0.02)], [0.05, 0.035], 'bege', lados=5)
        L.cano((0.13 * sx, -0.18, 0.02), (0.13 * sx, -0.23, 0.0), 0.02, 'bico_claro', lados=4, r2=0.005)
        L.tubo([(0.13 * sx, 0.16, zc - 0.1), (0.14 * sx, 0.16, 0.02)], [0.055, 0.04], 'bege', lados=5)
        L.caixa((0.06, 0.07, 0.025), (0.14 * sx, 0.15, 0), 'mamiferos_gerais_casco_tatu')
    # cauda curta e grossa com placas
    L.cano((0, 0.29, zc - 0.12), (0, 0.38, zc - 0.2), 0.04, 'mamiferos_gerais_casco_tatu', lados=5, r2=0.02)


L.principal(__file__, construir)
