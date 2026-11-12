"""Cobra-de-duas-cabeças (Amphisbaena frontalis) em curva: anfisbena grossa rosa-arroxeada com anéis claros, cabeça arredondada mais clara e cauda curta e rombuda que parece outra cabeça."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Amphisbaena frontalis'
NOME = 'Cobra-de-duas-cabeças'
NOME_EN = 'Frontal worm lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    r = 0.05
    pts = M.caminho_s(1.0, 0.24, ondas=0.9, raio=r, n=18, fase=0.8)
    tr, cab = M.serpente(pts, r, 'repteis_rosa_anel', cabeca='anfisbena', cor_cabeca='repteis_rosa_verme', pescoco=1.0, cauda=0.06, ponta=0.8)
    M.desenho(tr, 'faixas', 'repteis_rosa_verme', n=13, f0=0.06, f1=0.97, tam=0.12)
    M.cauda_ponta(tr, 'repteis_rosa_verme', frac=0.04)


L.principal(__file__, construir)
