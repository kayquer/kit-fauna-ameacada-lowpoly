"""Tatu-canastra em pé: o maior tatu, carapaça longa marrom-escura com muitas cintas e faixa amarelada na borda inferior, cabeça pequena e cônica, garras dianteiras enormes e cauda longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Priodontes maximus'
NOME = 'Tatu-canastra'
NOME_EN = 'Giant armadillo'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.5


def construir():
    zc = 0.3
    ys = [-0.36, -0.3, -0.1, 0.12, 0.3, 0.36]
    rs = [(0.13, 0.12), (0.2, 0.2), (0.24, 0.24), (0.24, 0.24), (0.2, 0.2), (0.12, 0.11)]
    L.tubo([(0, y, zc) for y in ys], rs, 'mamiferos_gerais_casco_tatu', lados=8)
    # borda inferior amarelada da carapaça
    L.tubo([(0, y, zc - r[1] * 0.6) for y, r in zip(ys[1:-1], rs[1:-1])],
           [(r[0] * 1.01, r[1] * 0.45) for r in rs[1:-1]], 'mamiferos_gerais_casco_claro', lados=8)
    # cintas móveis no meio da carapaça
    for y in (-0.16, -0.1, -0.04, 0.02, 0.08, 0.14):
        L.tubo([(0, y - 0.01, zc), (0, y + 0.01, zc)], [(0.247, 0.247), (0.247, 0.247)], 'marrom_escuro', lados=8,
               pontas=False)
    # cabeça pequena e cônica, orelhas curtas
    ch = M.cabeca((0, -0.33, zc - 0.04), 0.24, 0.07, 'cinza_claro', ang=25, focinho=0.5, r_focinho=0.03,
                  nariz='pele_rosa', r_olho=0.01, larg=0.9, olho_pos=0.3)
    c = ch['cranio']
    M.orelhas((0.04, c.y + 0.03, c.z + 0.04), 0.045, 0.025, 'cinza_claro', inclina=25)
    # patas curtas e grossas; garras dianteiras enormes
    for sx in (1, -1):
        L.tubo([(0.13 * sx, -0.22, zc - 0.05), (0.15 * sx, -0.25, 0.04)], [0.06, 0.05], 'cinza_claro', lados=5)
        for dx in (-0.02, 0.0, 0.02):
            L.cano(((0.15 + dx) * sx, -0.27, 0.04), ((0.15 + dx) * sx, -0.34, 0.0), 0.012, 'bico_claro', lados=3,
                   r2=0.003)
        L.tubo([(0.14 * sx, 0.22, zc - 0.05), (0.15 * sx, 0.2, 0.03)], [0.065, 0.055], 'cinza_claro', lados=5)
        L.caixa((0.08, 0.1, 0.03), (0.15 * sx, 0.18, 0), 'cinza_claro')
    # cauda longa e grossa coberta de escamas
    L.tubo([(0, 0.34, zc - 0.02), (0, 0.52, zc - 0.12), (0, 0.72, 0.04)], [0.06, 0.04, 0.012],
           'mamiferos_gerais_casco_tatu', lados=5)


L.principal(__file__, construir)
