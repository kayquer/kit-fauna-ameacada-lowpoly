"""Urutau-de-asa-branca pousado ereto na ponta de um toco: pequeno, pardo-acinzentado mosqueado, com uma grande mancha branca nas coberteiras da asa, olhos grandes amarelos, bico minúsculo e cauda longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Nyctibius leucopterus'
NOME = 'Urutau-de-asa-branca'
NOME_EN = 'White-winged potoo'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.27


def construir():
    import random
    G = M.ave(comp=0.11, larg=0.036, alt=0.036, incl=78, dorso='pardo', ventre='cinza_claro', ventre_esc=(0.8, 0.6),
              cabeca='pardo', cab_r=0.026, cab_esc=(1.05, 0.95, 0.85), bico=dict(comp=0.011, r=0.008, ang=30, curva=40,
              alt=0.6, larg=1.6, cor='pardo_escuro'), olho=dict(cor='amarelo_ouro', iris=True, r=0.22, az=45, el=20),
              asa=dict(cor='pardo', extra=0.12, ponta='pardo_escuro', ponta_ini=0.3),
              cauda=dict(comp=0.12, larg=0.014, ponta=0.019, forma='cunha', cor='pardo', ang=85, desl=0.4),
              pernas=dict(alt=0.007, r=0.0035, cor='pardo_escuro', pe=0.02), apoio='toco', apoio_r=0.024,
              apoio_comp=0.17, apoio_y=-0.017, apoio_cor='madeira')
    M.faixa_dobrada(G, [(-0.035, 0.022), (0.025, 0.024), (0.03, 0.002), (-0.03, -0.004)], 'branco')   # asa branca
    rnd = random.Random(9)
    for _ in range(7):
        M.mancha_corpo(G, rnd.uniform(-60, 120), rnd.uniform(-0.3, 0.35), (0.25, 0.3, 0.1), 'pardo_escuro',
                       par=rnd.random() < 0.5)
    M.olhos_por_cima(G)


L.principal(__file__, construir)
