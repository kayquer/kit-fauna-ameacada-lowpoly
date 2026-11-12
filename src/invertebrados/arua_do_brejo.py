"""Aruá-do-brejo rastejando: caramujo de água doce de concha globosa marrom-arroxeada, lisa e de espira baixa, pé largo cinza-escuro e tentáculos longos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Pomacea sordida'
NOME = 'Aruá-do-brejo'
NOME_EN = 'Sordid apple snail'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.07


def construir():
    pe = 'invertebrados_pe_caramujo'
    # pé e cabeça
    L.tubo([(0, -0.62, 0.06), (0, -0.5, 0.07), (0, -0.1, 0.07), (0, 0.3, 0.05), (0, 0.5, 0.02)],
           [(0.12, 0.05), (0.2, 0.07), (0.28, 0.07), (0.24, 0.05), 0], pe, lados=6)
    L.tubo([(0, -0.46, 0.1), (0, -0.56, 0.16), (0, -0.64, 0.14)], [0.11, 0.09, (0.08, 0.06)], pe, lados=6)
    L.par(L.cano, (0.05, -0.62, 0.16), (0.26, -0.96, 0.12), 0.022, pe, lados=4, r2=0.006)
    L.par(L.cano, (0.04, -0.6, 0.2), (0.1, -0.72, 0.28), 0.018, pe, lados=4, r2=0.01)
    L.olhos((0.08, -0.62, 0.22), 0.018)
    # concha globosa: espiral com voltas crescendo rápido, ápice para o lado e boca embaixo, sobre o pé
    M.espiral(3.0, 0.29, 0.27, 0.18, 0.3, 'invertebrados_concha', n=20, lados=8, eixo_rot=(0, 55, 0),
              pos=(0.1, 0.12, 0.7), cor_boca='marrom_escuro', fase=-25)


L.principal(__file__, construir)
