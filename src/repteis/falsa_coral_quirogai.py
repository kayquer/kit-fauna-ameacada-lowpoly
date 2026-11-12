"""Falsa-coral (Apostolepis quirogai) em S: cobrinha fina vermelha com a cabeça preta, faixa branca no focinho, colar claro na nuca e ponta da cauda preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Apostolepis quirogai'
NOME = 'Falsa-coral'
NOME_EN = "Quiroga's burrowing snake"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.45


def construir():
    r = 0.025
    pts = M.caminho_s(1.0, 0.22, ondas=1.7, raio=r, n=26, fase=0.6)
    tr, cab = M.serpente(pts, r, 'repteis_coral', cabeca='colubrideo', cor_cabeca='preto', pescoco=0.95, cauda=0.08, ponta=0.4)
    M.topo_cabeca(cab, 'branco', tam=(0.45, 0.18), avanco=0.38)
    M.faixa_em(tr, 0.03, r * 0.8, 'creme')
    M.faixa_em(tr, 0.07, r * 1.6, 'preto')
    M.cauda_ponta(tr, 'preto', frac=0.05)


L.principal(__file__, construir)
