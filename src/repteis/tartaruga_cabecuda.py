"""Tartaruga-cabeçuda nadando: tartaruga marinha de cabeça muito grande e larga com placas escuras, carapaça castanho-avermelhada em forma de coração com cinco pares de escudos laterais, nadadeiras amarelo-amarronzadas de borda escura e plastrão creme."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Caretta caretta'
NOME = 'Tartaruga-cabeçuda'
NOME_EN = 'Loggerhead sea turtle'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.1


def construir():
    t = M.tartaruga('repteis_cabecuda', 'repteis_pele_cabecuda', larg=0.84, alt=0.3, afinar=0.32, cab=0.2,
                    cab_comp=1.1, nad=0.58)
    # cabeça grande e larga (a marca da espécie), com bico forte
    y, z = t['cabeca_y'] + 0.03, t['z0'] + 0.07
    M.cabeca_tartaruga(y, z, 0.15, 'repteis_pele_cabecuda', comp=1.05, larg=0.95, alt=0.85,
                       bico=('repteis_cabecuda_escudo', 0.05, 0.02), olho=0.03)
    # placas escuras no alto da cabeça
    for dy, dx, tam in ((-0.07, 0.0, (0.06, 0.05, 0.012)), (0.0, 0.05, (0.045, 0.05, 0.012)),
                        (0.0, -0.05, (0.045, 0.05, 0.012)), (0.05, 0.0, (0.06, 0.04, 0.012))):
        M.placa((dx, y + dy, z + 0.12), (dx * 2, dy * 1.2, 1), (0, -1, 0), tam, 'repteis_cabecuda_escudo')
    no = t['no_casco']
    # escudos: 5 vertebrais e 5 pares de costais (a tartaruga-verde tem 4)
    for yy in (-0.34, -0.17, 0.0, 0.16, 0.3):
        p, n = no(0, yy, 0.004)
        M.placa(p, n, (0, 1, 0), (0.075, 0.065, 0.01), 'repteis_cabecuda_escudo')
    for yy in (-0.28, -0.14, 0.0, 0.14, 0.27):
        for s in (1, -1):
            p, n = no(s * 0.21, yy, 0.004)
            M.placa(p, n, (s * 0.4, 1, 0), (0.065, 0.06, 0.01), 'repteis_cabecuda_escudo')
    # borda escura das nadadeiras dianteiras
    for s in (1, -1):
        M.placa((s * 0.6, -0.17, t['z0'] - 0.04), (0, 0, 1), (s * 0.3, 1, 0), (0.05, 0.03, 0.012),
                'repteis_cabecuda_escudo')


L.principal(__file__, construir)
