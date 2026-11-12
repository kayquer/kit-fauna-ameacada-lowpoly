"""Parelheira (Philodryas livida) em S com a cabeça levantada: cobra longa e esguia cinza-oliva com as escamas orladas de escuro formando uma rede e cabeça esverdeada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Philodryas livida'
NOME = 'Parelheira'
NOME_EN = 'Livid green racer'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.0


def construir():
    r = 0.022
    pts = M.caminho_s(1.0, 0.23, ondas=1.8, raio=r, n=26, ergue=0.05)
    tr, cab = M.serpente(pts, r, 'repteis_areia_escura', cabeca='colubrideo', cor_cabeca='verde_oliva', cauda=0.28)
    M.desenho(tr, 'pintas', 'grafite', n=15, f0=0.06, f1=0.85, tam=0.9)
    M.desenho(tr, 'dorso', 'grafite', n=12, f0=0.07, f1=0.86, tam=0.35)


L.principal(__file__, construir)
