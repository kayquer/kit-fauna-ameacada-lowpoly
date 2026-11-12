"""Tartaruga-de-pente nadando: carapaça estreita em escudos âmbar com raios marrom-escuros e borda traseira serrilhada, cabeça fina com bico de gavião curvo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Eretmochelys imbricata'
NOME = 'Tartaruga-de-pente'
NOME_EN = 'Hawksbill sea turtle'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.9


def construir():
    t = M.tartaruga('repteis_ambar', 'repteis_ambar_escuro', larg=0.72, alt=0.28, afinar=0.4, cab=0.11, nad=0.56)
    z0 = t['z0']
    # cabeça estreita e comprida, com bico de gavião curvado para baixo
    M.cabeca_tartaruga(t['cabeca_y'] + 0.01, z0 + 0.07, 0.085, 'repteis_ambar_escuro', comp=1.45, larg=0.75, alt=0.85,
                       bico=('bico_claro', 0.06, 0.035), olho=0.02)
    M.placa((0, t['cabeca_y'] - 0.01, z0 + 0.135), (0, -0.25, 1), (0, -1, 0), (0.04, 0.07, 0.01), 'repteis_ambar')
    no = t['no_casco']
    # escudos imbricados: raios escuros em leque em cada escudo
    for y in (-0.33, -0.16, 0.01, 0.18, 0.33):
        p, n = no(0, y + 0.03, 0.004)
        M.placa(p, n, (0.5, 1, 0), (0.018, 0.06, 0.01), 'repteis_ambar_escuro')
        p, n = no(0.03, y - 0.02, 0.004)
        M.placa(p, n, (-0.5, 1, 0), (0.018, 0.05, 0.01), 'repteis_ambar_escuro')
    for y in (-0.24, -0.07, 0.1, 0.25):
        for s in (1, -1):
            for dx, ang in ((0.13, 0.9), (0.2, 0.2), (0.25, -0.6)):
                p, n = no(s * dx, y, 0.004)
                M.placa(p, n, (s * ang, 1, 0), (0.016, 0.055, 0.01), 'repteis_ambar_escuro')
    # borda traseira serrilhada
    for s in (1, -1):
        for k, (x, y) in enumerate(((0.2, 0.36), (0.15, 0.43), (0.08, 0.48))):
            M.placa((s * x, y, z0 + 0.01), (0, 0, 1), (s * x, y, 0), (0.025, 0.045, 0.012), 'repteis_ambar')
    M.placa((0, 0.51, z0 + 0.01), (0, 0, 1), (0, 1, 0), (0.025, 0.045, 0.012), 'repteis_ambar')


L.principal(__file__, construir)
