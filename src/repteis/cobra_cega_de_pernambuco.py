"""Cobra-cega-de-pernambuco em S: corpo cilíndrico preto-acastanhado brilhante da mesma grossura até as pontas, cabeça arredondada com olhos minúsculos e cauda curtíssima com espinho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Amerotyphlops paucisquamus'
NOME = 'Cobra-cega-de-pernambuco'
NOME_EN = 'Pernambuco blind snake'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    r = 0.035
    pts = M.caminho_s(1.0, 0.27, ondas=1.0, raio=r, n=20, fase=0.5)
    tr, cab = M.serpente(pts, r, 'repteis_preto_brilho', cabeca='cega', pescoco=1.0, cauda=0.05, ponta=0.55, cor_cabeca='marrom_escuro')
    M.cauda_ponta(tr, 'marrom_escuro', frac=0.03)


L.principal(__file__, construir)
