"""Cobrinha (Echinanthera cephalomaculata) em S: corpo cinza-pardo com uma fileira de pintas pretas de cada lado do dorso e cabeça clara com grande mancha preta no alto e faixa preta pelo olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Echinanthera cephalomaculata'
NOME = 'Cobrinha'
NOME_EN = 'Spot-headed echinanthera'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.5


def construir():
    r = 0.028
    pts = M.caminho_s(1.0, 0.20, ondas=1.5, raio=r, n=26, fase=0.3, ergue=0.03)
    tr, cab = M.serpente(pts, r, 'repteis_areia_escura', cabeca='colubrideo', cor_cabeca='creme')
    M.desenho(tr, 'pintas', 'preto', n=16, f0=0.06, f1=0.9, tam=1.3)
    M.topo_cabeca(cab, 'preto', tam=(0.6, 0.45), avanco=-0.12)
    M.faixa_olho(cab, 'preto', larg=0.3, alt=0.1)


L.principal(__file__, construir)
