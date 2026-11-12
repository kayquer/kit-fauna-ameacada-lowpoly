"""Cobra-de-duas-cabeças (Amphisbaena supernumeraria) em S: anfisbena fina e comprida, rosa-clara com muitos anéis, cabeça arredondada sem olhos aparentes e cauda rombuda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Amphisbaena supernumeraria'
NOME = 'Cobra-de-duas-cabeças'
NOME_EN = 'Catimbau worm lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.25


def construir():
    r = 0.025
    pts = M.caminho_s(1.0, 0.26, ondas=1.7, raio=r, n=26, fase=0.0)
    tr, cab = M.serpente(pts, r, 'flor_rosa', cabeca='anfisbena', cor_cabeca='repteis_rosa_verme', pescoco=1.0, cauda=0.05, ponta=0.7)
    M.desenho(tr, 'faixas', 'repteis_rosa_verme', n=16, f0=0.05, f1=0.97, tam=0.15)


L.principal(__file__, construir)
