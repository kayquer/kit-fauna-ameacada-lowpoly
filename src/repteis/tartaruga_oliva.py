"""Tartaruga-oliva nadando: a menor das marinhas, carapaça quase redonda e alta, lisa, cinza-oliva com muitos escudos laterais, cabeça grande e triangular."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Lepidochelys olivacea'
NOME = 'Tartaruga-oliva'
NOME_EN = 'Olive ridley sea turtle'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.7


def construir():
    t = M.tartaruga('repteis_oliva', 'repteis_oliva_pele', larg=0.95, alt=0.33, afinar=0.12, cab=0.14, nad=0.5,
                    nad_larg=0.17)
    z0 = t['z0']
    M.cabeca_tartaruga(t['cabeca_y'] + 0.03, z0 + 0.06, 0.11, 'repteis_oliva_pele', comp=1.2, larg=0.95, alt=0.85,
                       bico=('repteis_oliva', 0.03, 0.012))
    no = t['no_casco']
    # quilha dorsal discreta e seis pares de escudos costais (mais que nas outras marinhas)
    for y in (-0.32, -0.16, 0.0, 0.16, 0.31):
        p, n = no(0, y, 0.006)
        M.placa(p, n, (0, 1, 0), (0.05, 0.075, 0.016), 'repteis_casco_verde')
    for y in (-0.3, -0.18, -0.06, 0.06, 0.18, 0.29):
        for s in (1, -1):
            p, n = no(s * 0.25, y, 0.004)
            M.placa(p, n, (s * 0.3, 1, 0), (0.05, 0.05, 0.01), 'repteis_casco_verde')


L.principal(__file__, construir)
