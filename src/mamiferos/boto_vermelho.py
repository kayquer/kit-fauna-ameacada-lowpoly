"""Boto-vermelho nadando: golfinho de rio cor-de-rosa, testa (melão) arredondada e saliente, bico longo e fino, crista baixa no lugar da dorsal e peitorais grandes como remos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Inia geoffrensis'
NOME = 'Boto-vermelho'
NOME_EN = 'Amazon river dolphin'
CATEGORIA = 'EN'
TAMANHO_REAL = 2.5


def construir():
    cor = 'mamiferos_gerais_rosa_boto'
    perfil = [(-0.68, 0.33, 0.07, 0.08), (-0.55, 0.34, 0.11, 0.12), (-0.35, 0.33, 0.15, 0.16), (0.0, 0.33, 0.16, 0.17),
              (0.35, 0.31, 0.1, 0.11), (0.62, 0.29, 0.04, 0.045), (0.75, 0.28, 0.02, 0.02)]
    M.corpo_aquatico(perfil, cor, ventre='rosa', ventre_dz=0.4, ventre_esc=(0.85, 0.66))
    # melão arredondado e bico longo com pelos
    L.esfera(0.085, (0, -0.68, 0.38), cor, escala=(0.9, 0.9, 0.9))
    L.tubo([(0, -0.72, 0.31), (0, -0.88, 0.3), (0, -1.0, 0.29)], [(0.045, 0.04), (0.03, 0.028), (0.018, 0.016)], cor,
           lados=5)
    L.olhos((0.07, -0.65, 0.33), 0.009)
    # crista dorsal baixa e comprida
    M.dorsal((0, 0.1, 0.48), 0.28, 0.04, cor, esp=0.025, forma='corcova')
    M.peitorais((0.13, -0.38, 0.24), 0.2, 0.1, cor, cai=35, recua=30, esp=0.018, forma='remo')
    M.caudal((0, 0.72, 0.28), 0.36, 0.13, cor, esp=0.015)


L.principal(__file__, construir)
