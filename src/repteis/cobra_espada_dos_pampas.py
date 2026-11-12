"""Cobra-espada-dos-pampas em S: corpo pardo-oliva com duas listras escuras finas ao longo do dorso, ventre claro aparecendo nos flancos e cabeça estreita."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Calamodontophis paucidens'
NOME = 'Cobra-espada-dos-pampas'
NOME_EN = 'Pampas sword snake'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.55


def construir():
    r = 0.03
    pts = M.caminho_s(1.0, 0.20, ondas=1.5, raio=r, n=26)
    tr, cab = M.serpente(pts, r, 'repteis_oliva_cobra', cabeca='colubrideo', pescoco=0.8)
    for ang in (65, 115):
        M.listra(tr, 0.02, 0.85, ang, r * 0.18, 'marrom_escuro', n=10)
    for ang in (8, 172):
        M.listra(tr, 0.02, 0.8, ang, r * 0.2, 'creme_ventre', n=10)


L.principal(__file__, construir)
