"""Pilrito-acanelado em pé: cara e partes de baixo cor de camurça, dorso escamado de pardo-escuro com bordas claras, cabeça pequena e redonda de olho grande, bico preto curto e pernas amarelo-alaranjadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Calidris subruficollis'
NOME = 'Pilrito-acanelado'
NOME_EN = 'Buff-breasted sandpiper'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    G = M.limicola(0.20, 'pardo', bico_comp=0.1, cabeca='bege', ventre='bege', ventre_esc=(0.95, 0.78), incl=14,
                   cab_r=0.2 * 0.52 * 0.17, pernas=dict(cor='bico_amarelo'), olho=dict(r=0.2))
    M.capuz(G, 'pardo', dy=0.1, dz=0.3)                                      # coroa estriada
    for s, a in ((0.15, 75), (0.0, 85), (-0.14, 70), (0.08, 52), (-0.06, 55), (0.22, 95)):
        M.mancha_corpo(G, a, s, (0.2, 0.22, 0.08), 'marrom_escuro')          # escamas do dorso
    M.olhos_por_cima(G)


L.principal(__file__, construir)
