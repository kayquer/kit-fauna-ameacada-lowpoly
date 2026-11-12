"""Cobra-de-duas-cabeças (Leposternon scutigerum) em S: anfisbena robusta pardo-rosada com anéis bem marcados, cabeça em pá coberta por escudos e cauda rombuda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Leposternon scutigerum'
NOME = 'Cobra-de-duas-cabeças'
NOME_EN = 'Armored shovel-headed worm lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.35


def construir():
    r = 0.045
    pts = M.caminho_s(1.0, 0.22, ondas=1.0, raio=r, n=20, fase=1.2)
    tr, cab = M.serpente(pts, r, 'repteis_rosa_anel', cabeca='pa', cor_cabeca='repteis_areia_escura', pescoco=1.0, cauda=0.06, ponta=0.75)
    M.desenho(tr, 'faixas', 'marrom_medio', n=14, f0=0.06, f1=0.97, tam=0.12)
    M.topo_cabeca(cab, 'repteis_bronze', tam=(0.5, 0.35), avanco=0.1)


L.principal(__file__, construir)
