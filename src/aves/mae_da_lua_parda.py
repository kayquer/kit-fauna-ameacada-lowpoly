"""Mãe-da-lua-parda pousada ereta na ponta de um toco: corpo castanho mosqueado de escuro e ocre, cabeça larga de bico minúsculo e grandes olhos amarelos, e cauda muito longa caída junto ao toco."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Nyctibius aethereus aethereus'
NOME = 'Mãe-da-lua-parda'
NOME_EN = 'Long-tailed potoo'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.5


def construir():
    import random
    G = M.ave(comp=0.2, larg=0.065, alt=0.065, incl=80, dorso='castanho', ventre='ocre', ventre_esc=(0.8, 0.6),
              cabeca='castanho', cab_r=0.045, cab_esc=(1.05, 0.95, 0.85), bico=dict(comp=0.02, r=0.014, ang=30, curva=40,
              alt=0.6, larg=1.6, cor='pardo_escuro'), olho=dict(cor='amarelo_ouro', iris=True, r=0.22, az=45, el=20),
              asa=dict(cor='castanho', extra=0.12, ponta='pardo_escuro', ponta_ini=0.35),
              cauda=dict(comp=0.25, larg=0.025, ponta=0.035, forma='cunha', cor='castanho', ang=86, desl=0.4),
              pernas=dict(alt=0.012, r=0.006, cor='pardo_escuro', pe=0.035), apoio='toco', apoio_r=0.042,
              apoio_comp=0.34, apoio_y=-0.03, apoio_cor='madeira')
    rnd = random.Random(5)
    for _ in range(10):
        M.mancha_corpo(G, rnd.uniform(-60, 120), rnd.uniform(-0.3, 0.35), (0.25, 0.3, 0.1),
                       rnd.choice(('pardo_escuro', 'ocre')), par=rnd.random() < 0.5)
    for f in (0.3, 0.6, 0.85):
        M.faixa_cauda(G, f, f + 0.07, 'pardo_escuro')
    M.olhos_por_cima(G)


L.principal(__file__, construir)
