"""Jacucaca em pé no chão: jacu marrom-escuro com uma sobrancelha branca larga e marcante, pescoço e peito estriados de branco, barbela vermelha, cauda longa e pernas avermelhadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Penelope jacucaca'
NOME = 'Jacucaca'
NOME_EN = 'White-browed guan'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.7


def construir():
    G = M.cracideo(0.7, 'marrom_escuro', cabeca='marrom_escuro', pernas=dict(cor='vermelho_escuro'))
    M.mancha_cabeca(G, 58, 35, (0.26, 1.05, 0.12), 'branco')                 # sobrancelha branca
    M.mancha_cabeca(G, 60, 2, (0.4, 0.55, 0.1), 'cinza')                     # face nua
    M.barbela(G, 'vermelho')
    for s, a in ((0.38, -70), (0.32, -40), (0.42, -20), (0.25, -60), (0.3, -85), (0.18, -30)):
        M.mancha_corpo(G, a, s, (0.08, 0.25, 0.08), 'branco')                # estrias brancas
    M.olhos_por_cima(G)


L.principal(__file__, construir)
