"""Lagartinho (Calyptommatus leiolepis) serpenteando na areia: lagarto sem patas da frente e com as de trás reduzidas a cotos, corpo liso rosado-bege, focinho pontudo e olhos cobertos de escamas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Calyptommatus leiolepis'
NOME = 'Lagartinho'
NOME_EN = 'Smooth-scaled calyptommatus'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def construir():
    r = 0.03
    pts = M.caminho_s(1.0, 0.22, ondas=1.2, raio=r, n=22, fase=0.4)
    tr, cab = M.serpente(pts, r, 'repteis_rosa_verme', cabeca='colubrideo', cor_cabeca='bege', pescoco=0.9, cauda=0.45, olho=False)
    M.listra(tr, 0.02, 0.8, 90, r * 0.45, 'pele_rosa', n=10)
    for ang in (-20, 200):
        p, n, d = tr.superficie(0.52, ang, 0.85)
        L.cano(tuple(p), tuple(p + n * r * 0.7 + d * r * 0.5), r * 0.22, 'repteis_rosa_verme', lados=3, r2=0)


L.principal(__file__, construir)
