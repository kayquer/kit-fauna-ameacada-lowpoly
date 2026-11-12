"""Cobra-cega-das-dunas em S: cobrinha fina e cilíndrica parda-rosada com o dorso mais escuro, cabeça arredondada de olhos minúsculos e cauda curtíssima."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Amerotyphlops amoipira'
NOME = 'Cobra-cega-das-dunas'
NOME_EN = 'Amoipira blind snake'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.2


def construir():
    r = 0.028
    pts = M.caminho_s(1.0, 0.24, ondas=1.6, raio=r, n=24, fase=0.2)
    tr, cab = M.serpente(pts, r, 'repteis_rosa_verme', cabeca='cega', pescoco=1.0, cauda=0.05, ponta=0.5)
    M.listra(tr, 0.02, 0.97, 90, r * 0.55, 'repteis_bronze', n=12)


L.principal(__file__, construir)
