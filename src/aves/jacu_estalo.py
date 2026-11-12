"""Jacu-estalo em pé no chão: cuco terrícola de pernas longas, topete azul-escuro, faixa preta no peito, dorso pardo-oliva, ventre bege, cauda longa arroxeada, bico amarelado e pele azul atrás do olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Neomorphus geoffroyi'
NOME = 'Jacu-estalo'
NOME_EN = 'Rufous-vented ground-cuckoo'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.5


def construir():
    G = M.ave(comp=0.19, larg=0.058, alt=0.062, incl=16, dorso='castanho', ventre='bege', ventre_esc=(0.9, 0.72),
              cabeca='castanho', cab_r=0.036, cab_esc=(0.9, 1.15, 0.95), pescoco=0.05, pesc_ang=55,
              bico=dict(comp=0.045, r=0.011, ang=8, curva=20, cor='amarelo_claro'),
              asa=dict(cor='verde_oliva', extra=0.05, ponta='pardo_escuro', ponta_ini=0.25),
              cauda=dict(comp=0.24, larg=0.022, ponta=0.035, forma='leque', cor='vinho', ang=-4, desl=0.3),
              pernas=dict(alt=0.1, r=0.0075, cor='cinza', pe=0.045))
    M.crista(G, 'azul_escuro', comp=1.6, alt=0.7, pontas=3, el=70, frente=-0.1)   # topete
    M.mancha_cabeca(G, 95, 15, (0.4, 0.5, 0.12), 'azul_celeste')             # pele azul atrás do olho
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.38, (0.45, 0.3, 0.15), 'preto')               # faixa preta do peito
    M.mancha_corpo(G, -90, -0.35, (0.4, 0.4, 0.2), 'ferrugem', par=False)   # infracaudais ruivas


L.principal(__file__, construir)
