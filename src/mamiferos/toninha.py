"""Toninha nadando: golfinho pequeno pardo-acinzentado com bico extremamente longo e fino, testa arredondada, dorsal pequena de ponta arredondada e peitorais largas em espátula."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Pontoporia blainvillei'
NOME = 'Toninha'
NOME_EN = 'Franciscana'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.6


def construir():
    cor = 'mamiferos_gerais_toninha'
    perfil = [(-0.55, 0.33, 0.07, 0.07), (-0.45, 0.35, 0.11, 0.12), (-0.2, 0.34, 0.14, 0.15), (0.15, 0.32, 0.12, 0.13),
              (0.45, 0.3, 0.05, 0.06), (0.6, 0.29, 0.02, 0.02)]
    M.corpo_aquatico(perfil, cor, ventre='bege', ventre_dz=0.4, ventre_esc=(0.85, 0.66))
    # bico muito longo e fino
    L.tubo([(0, -0.56, 0.31), (0, -0.8, 0.3), (0, -1.0, 0.29)], [(0.035, 0.03), (0.018, 0.016), (0.01, 0.009)], cor,
           lados=5)
    L.olhos((0.07, -0.5, 0.33), 0.009)
    M.dorsal((0, 0.05, 0.46), 0.14, 0.07, cor, esp=0.02, forma='corcova')
    M.peitorais((0.11, -0.3, 0.25), 0.13, 0.09, cor, cai=35, recua=30, esp=0.015, forma='remo')
    M.caudal((0, 0.58, 0.29), 0.3, 0.11, cor, esp=0.015)


L.principal(__file__, construir)
