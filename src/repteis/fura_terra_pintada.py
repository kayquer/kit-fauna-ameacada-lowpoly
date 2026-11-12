"""Fura-terra-pintada em S: corpo vermelho-alaranjado salpicado de manchinhas pretas em faixas, cabeça preta com colar branco e preto na nuca."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Phalotris multipunctatus'
NOME = 'Fura-terra-pintada'
NOME_EN = 'Spotted burrowing snake'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.55


def construir():
    r = 0.03
    pts = M.caminho_s(1.0, 0.20, ondas=1.5, raio=r, n=26, fase=0.2)
    tr, cab = M.serpente(pts, r, 'repteis_coral', cabeca='colubrideo', cor_cabeca='preto', pescoco=0.9, cauda=0.1, ponta=0.3)
    M.faixa_em(tr, 0.03, r * 0.9, 'branco')
    M.faixa_em(tr, 0.075, r * 1.4, 'preto')
    M.desenho(tr, 'faixas', 'preto', n=12, f0=0.12, f1=0.97, tam=0.35)
    M.desenho(tr, 'pintas', 'preto', n=10, f0=0.12, f1=0.95, tam=0.6)


L.principal(__file__, construir)
