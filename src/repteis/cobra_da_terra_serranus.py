"""Cobra-da-terra (Atractus serranus) em S: cobrinha cilíndrica cinza-escura azulada quase uniforme, com o ventre claro aparecendo nos flancos e cabeça pequena que não se destaca do pescoço."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Atractus serranus'
NOME = 'Cobra-da-terra'
NOME_EN = 'Serra ground snake'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.35


def construir():
    r = 0.035
    pts = M.caminho_s(1.0, 0.24, ondas=1.2, raio=r, n=22, fase=0.9)
    tr, cab = M.serpente(pts, r, 'grafite', cabeca='colubrideo', pescoco=0.92, cauda=0.1, ponta=0.25)
    for ang in (5, 175):
        M.listra(tr, 0.03, 0.88, ang, r * 0.28, 'cinza_claro', n=10)
    M.desenho(tr, 'dorso', 'preto', n=10, f0=0.08, f1=0.85, tam=0.5)


L.principal(__file__, construir)
