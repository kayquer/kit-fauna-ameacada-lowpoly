"""Cobra-de-duas-cabeças (Leposternon octostegum) em S: anfisbena rosada de corpo cilíndrico todo em anéis, cabeça em pá achatada amarelada para cavar e cauda curta e rombuda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Leposternon octostegum'
NOME = 'Cobra-de-duas-cabeças'
NOME_EN = 'Bahia shovel-headed worm lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    r = 0.04
    pts = M.caminho_s(1.0, 0.2, ondas=1.1, raio=r, n=20, fase=0.3)
    tr, cab = M.serpente(pts, r, 'repteis_rosa_verme', cabeca='pa', cor_cabeca='bege', pescoco=1.0, cauda=0.06, ponta=0.7)
    M.desenho(tr, 'faixas', 'repteis_rosa_anel', n=14, f0=0.06, f1=0.97, tam=0.12)


L.principal(__file__, construir)
