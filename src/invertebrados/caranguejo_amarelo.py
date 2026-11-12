"""Caranguejo-amarelo em pé: caranguejo-terrestre todo amarelo-alaranjado, carapaça larga e lisa, olhos escuros em pedúnculos e duas garras iguais de pontas claras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Johngarthia lagostoma'
NOME = 'Caranguejo-amarelo'
NOME_EN = 'Yellow land crab'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.25


def construir():
    am, lr = 'invertebrados_amarelo_carang', 'laranja'
    z = 0.34
    L.tubo([(0, -0.38, z), (0, -0.33, z + 0.03), (0, -0.05, z + 0.05), (0, 0.2, z + 0.03), (0, 0.32, z - 0.01)],
           [(0.36, 0.08), (0.46, 0.14), (0.48, 0.16), (0.4, 0.13), (0.22, 0.07)], am, lados=8)
    L.tubo([(0, -0.3, z - 0.1), (0, 0.22, z - 0.1)], [(0.32, 0.05), (0.26, 0.04)], 'creme_ventre', lados=6)
    L.mancha((0.0, -0.08, z + 0.2), (0.12, 0.16, 0.02), lr)   # mancha laranja no meio da carapaça
    for s in (1, -1):
        L.cano((s * 0.15, -0.35, z + 0.05), (s * 0.2, -0.42, z + 0.16), 0.022, am, lados=4)
    L.olhos((0.2, -0.42, z + 0.18), 0.035)
    for s in (1, -1):
        M.garra((s * 0.3, -0.26, z - 0.04), (s * 0.5, -0.42, z), (s * 0.48, -0.62, z - 0.04),
                (s * 0.34, -0.92, z - 0.08), 0.07, lr, cor_dedo='bege', palma=1.2, abre=0.3)
    M.pernas_caranguejo((-0.12, 0.02, 0.15, 0.27), 0.4, z - 0.04, 0.58, 0.12, 0.05, lr)


L.principal(__file__, construir)
