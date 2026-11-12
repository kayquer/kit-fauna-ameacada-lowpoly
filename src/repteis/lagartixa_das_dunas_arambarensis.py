"""Lagartixa-das-dunas (Liolaemus arambarensis) rente à areia: lagartixa cor de areia com listras pardas finas ao longo do dorso e dos flancos, cauda listrada e cabeça curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Liolaemus arambarensis'
NOME = 'Lagartixa-das-dunas'
NOME_EN = 'Arambaré tree iguana'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def construir():
    c = M.lagarto('repteis_areia', cor_cauda='repteis_areia', larg=0.12, alt=0.075, cab_comp=0.23, cab_larg=0.105, focinho=0.5,
                  cauda=1.45, curva=0.4, perna=0.95)
    t = c['tronco']
    for ang in (75, 105, 35, 145):
        M.listra(t, 0.0, 1.0, ang, 0.009, 'repteis_areia_escura', n=5)
    for ang in (55, 125):
        M.listra(t, 0.0, 1.0, ang, 0.008, 'repteis_areia_clara', n=5)
    for ang in (75, 105):
        M.listra(c['cauda'], 0.0, 0.6, ang, 0.007, 'repteis_areia_escura', n=4)


L.principal(__file__, construir)
