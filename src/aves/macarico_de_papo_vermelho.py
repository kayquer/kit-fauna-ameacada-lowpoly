"""Maçarico-de-papo-vermelho em pé (plumagem nupcial): cara, peito e barriga cor de tijolo, dorso cinza mosqueado de preto e ferrugem, bico preto reto e médio e pernas esverdeadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Calidris canutus'
NOME = 'Maçarico-de-papo-vermelho'
NOME_EN = 'Red knot'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.25


def construir():
    G = M.limicola(0.25, 'cinza', bico_comp=0.14, cabeca='ferrugem_claro', ventre='ferrugem_claro',
                   ventre_esc=(0.95, 0.75), pernas=dict(cor='verde_oliva'))
    M.capuz(G, 'cinza', dy=0.15, dz=0.28)                                    # coroa e nuca cinza
    for s, a in ((0.15, 75), (0.0, 85), (-0.12, 70), (0.08, 55), (-0.05, 100)):
        M.mancha_corpo(G, a, s, (0.2, 0.25, 0.08), 'preto')
    for s, a in ((0.1, 65), (-0.06, 60), (0.02, 95)):
        M.mancha_corpo(G, a, s, (0.15, 0.2, 0.08), 'ferrugem')
    M.mancha_corpo(G, -90, -0.3, (0.45, 0.5, 0.2), 'branco', par=False)      # infracaudais brancas
    M.olhos_por_cima(G)


L.principal(__file__, construir)
