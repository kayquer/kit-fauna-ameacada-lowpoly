"""Maçarico-rasteirinho em pé: maçarico miúdo cinza-pardo com o dorso estriado de escuro, sobrancelha clara, barriga branca, bico preto curto e reto de ponta grossa e pernas pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Calidris pusilla'
NOME = 'Maçarico-rasteirinho'
NOME_EN = 'Semipalmated sandpiper'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def construir():
    G = M.limicola(0.15, 'pardo', bico_comp=0.14, bico=dict(r=0.15 * 0.52 * 0.045))
    M.mancha_cabeca(G, 55, 40, (0.28, 0.75, 0.1), 'branco')                  # sobrancelha clara
    for s, a in ((0.15, 70), (0.0, 80), (-0.15, 65), (0.05, 50), (-0.08, 90)):
        M.mancha_corpo(G, a, s, (0.18, 0.28, 0.08), 'marrom_escuro')         # estrias do dorso


L.principal(__file__, construir)
