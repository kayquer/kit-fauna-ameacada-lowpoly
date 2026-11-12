"""Jacu-de-barriga-castanha em pé no chão: dorso pardo-oliva, barriga e pescoço castanho-avermelhados, peito salpicado de branco, cara cinza nua, barbela vermelha, cauda longa e pernas vermelhas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Penelope ochrogaster'
NOME = 'Jacu-de-barriga-castanha'
NOME_EN = 'Chestnut-bellied guan'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.75


def construir():
    G = M.cracideo(0.75, 'castanho_jacu', ventre='ferrugem', ventre_esc=(0.92, 0.75), pesc_cor='ferrugem',
                   cabeca='castanho_jacu', pernas=dict(cor='vermelho_escuro'))
    M.barbela(G, 'vermelho')
    M.mancha_cabeca(G, 55, 8, (0.5, 0.75, 0.12), 'cinza')                    # face nua cinza
    for s, a in ((0.38, -70), (0.32, -40), (0.42, -20), (0.25, -60), (0.3, -85)):
        M.mancha_corpo(G, a, s, (0.12, 0.18, 0.08), 'branco')                # salpicado branco do peito
    M.olhos_por_cima(G)


L.principal(__file__, construir)
