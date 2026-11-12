"""Pato-mergulhão em pé sobre uma pedra: corpo cinza-escuro esguio, cabeça preta com longo topete desgrenhado, bico preto fino e serrilhado, espelho branco na asa e pés vermelhos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Mergus octosetaceus'
NOME = 'Pato-mergulhão'
NOME_EN = 'Brazilian merganser'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.55


def construir():
    G = M.ave(comp=0.36, larg=0.075, alt=0.075, incl=4, dorso='grafite', ventre='cinza_claro', ventre_esc=(0.9, 0.7),
              cabeca='preto', cab_r=0.045, cab_esc=(0.8, 1.3, 0.9), pescoco=0.09, pesc_ang=48, pesc_cor='preto',
              bico=dict(comp=0.08, r=0.01, ang=4, curva=12, cor='preto'),
              asa=dict(cor='grafite', ponta='preto', ponta_ini=0.25, extra=0.05, faixas=[(0.02, 0.24, 'branco')]),
              cauda=dict(comp=0.08, larg=0.03, ponta=0.04, forma='leque', cor='grafite', ang=8),
              pernas=dict(alt=0.035, r=0.01, cor='vermelho', pe=0.07), apoio='pedra')
    M.crista(G, 'preto', comp=1.9, alt=0.55, pontas=3, el=55, frente=0.0)     # topete desgrenhado
    for s, a in ((0.1, -20), (-0.05, -30), (0.2, -35)):
        M.mancha_corpo(G, a, s, (0.2, 0.08, 0.06), 'grafite')                # flancos barrados


L.principal(__file__, construir)
