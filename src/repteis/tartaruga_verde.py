"""Tartaruga-verde nadando: carapaça lisa oval oliva-amarronzada com raios claros nos escudos, cabeça curta e arredondada de escamas claras e plastrão creme."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Chelonia mydas'
NOME = 'Tartaruga-verde'
NOME_EN = 'Green sea turtle'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    t = M.tartaruga('repteis_casco_verde', 'repteis_pele_verde', larg=0.8, alt=0.27, afinar=0.25, cab=0.13, nad=0.6)
    M.cabeca_tartaruga(t['cabeca_y'] + 0.02, t['z0'] + 0.06, 0.1, 'repteis_pele_verde', comp=1.15, larg=0.85, alt=0.8)
    # escamas claras no alto da cabeça
    M.placa((0, t['cabeca_y'] - 0.01, t['z0'] + 0.135), (0, -0.2, 1), (0, -1, 0), (0.05, 0.07, 0.01), 'repteis_raio_claro')
    no = t['no_casco']
    # escudos: 5 vertebrais e 4 pares de costais, com raios claros saindo do centro
    for y in (-0.34, -0.17, 0.0, 0.17, 0.32):
        p, n = no(0, y, 0.004)
        M.placa(p, n, (0, 1, 0), (0.075, 0.07, 0.01), 'repteis_escudo_verde')
    for y in (-0.25, -0.08, 0.09, 0.25):
        for s in (1, -1):
            p, n = no(s * 0.2, y, 0.004)
            M.placa(p, n, (s * 0.4, 1, 0), (0.07, 0.075, 0.01), 'repteis_escudo_verde')
    # bordas mais escuras nas nadadeiras
    for s in (1, -1):
        M.placa((s * 0.62, -0.17, t['z0'] - 0.04), (0, 0, 1), (s * 0.3, 1, 0), (0.05, 0.03, 0.012), 'marrom_escuro')


L.principal(__file__, construir)
