"""Azulona em pé no chão: inambu grande e arredondado, cinza-azulado finamente barrado de escuro, cauda quase invisível, pescoço com estrias brancas dos lados, garganta clara e pernas cinza-azuladas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Tinamus tao'
NOME = 'Azulona'
NOME_EN = 'Grey tinamou'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.46


def construir():
    G = M.ave(comp=0.27, larg=0.1, alt=0.1, incl=8, dorso='azulona', ventre='cinza', ventre_esc=(0.92, 0.72),
              cabeca='grafite', cab_r=0.036, cab_esc=(0.9, 1.2, 0.9), pescoco=0.08, pesc_ang=55, pesc_cor='azulona',
              bico=dict(comp=0.04, r=0.009, ang=12, curva=10, cor='grafite'),
              asa=dict(cor='azulona', extra=-0.05, alt=0.9),
              cauda=dict(comp=0.03, larg=0.03, ponta=0.03, forma='leque', cor='azulona', ang=30),
              pernas=dict(alt=0.07, r=0.01, cor='cinza_azulado', pe=0.05))
    M.mancha_cabeca(G, 95, -35, (0.3, 1.1, 0.1), 'branco')                   # estria branca do pescoço
    M.mancha_cabeca(G, 0, -50, (0.55, 0.55, 0.12), 'cinza_claro', par=False)  # garganta clara
    for s in (0.25, 0.1, -0.05, -0.2, -0.35):
        for a in (90, 50, 15):
            M.mancha_corpo(G, a, s, (0.35, 0.04, 0.05), 'grafite', par=(a != 90))   # barrado fino


L.principal(__file__, construir)
