"""Jacamim-de-costas-escuras em pé no chão: ave corcunda e redonda toda preta, de costas pardo-escuras, pescoço comprido curvado, cabeça pequena de bico curto e claro, pernas compridas e cauda curta escondida."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Psophia obscura'
NOME = 'Jacamim-de-costas-escuras'
NOME_EN = 'Dark-winged trumpeter'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.5


def construir():
    comp = 0.2
    G = M.ave(comp=comp, larg=comp * 0.42, alt=comp * 0.45, incl=-8, dorso='preto', cabeca='preto',
              cab_r=comp * 0.17, cab_esc=(0.9, 1.15, 0.95), pescoco=comp * 0.55, pesc_ang=62, pesc_r=comp * 0.09,
              bico=dict(comp=comp * 0.14, r=comp * 0.04, ang=18, curva=25, cor='bico_claro'),
              olho=dict(r=0.18),
              cauda=dict(comp=comp * 0.25, larg=comp * 0.15, ponta=comp * 0.2, forma='leque', cor='preto', ang=-25),
              pernas=dict(alt=comp * 0.95, r=comp * 0.035, cor='grafite', pe=comp * 0.3, s=0.0))
    # costas e asas fechadas pardo-escuras: cópia menor do tronco, mais alta, que aflora só na corcunda
    C, d, n = G['C'], G['d'], G['n']
    ss, fr = (-0.42, -0.25, 0.0, 0.25, 0.4), (0.35, 0.78, 0.95, 0.82, 0.45)
    L.tubo([tuple(C + d * (s_ * comp) + n * (G['alt'] * 0.16)) for s_ in ss],
           [(G['larg'] * f * 0.96, G['alt'] * f * 0.9) for f in fr], 'marrom_escuro', lados=8, nome='costas')

L.principal(__file__, construir)
