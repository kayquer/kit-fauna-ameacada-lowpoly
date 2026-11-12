"""Capitão-de-cinta macho pousado num galho: dorso, cara e asas pretos, coroa vermelha, garganta e peito brancos, cinta preta na barriga, flancos canela e bico grosso cinza-escuro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Capito dayi'
NOME = 'Capitão-de-cinta'
NOME_EN = 'Black-girdled barbet'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.17


def construir():
    G = M.ave(comp=0.085, larg=0.032, alt=0.034, incl=45, dorso='preto', ventre='branco', ventre_esc=(0.92, 0.75),
              cabeca='preto', cab_r=0.024, bico=dict(comp=0.022, r=0.008, ang=10, curva=12, cor='grafite'),
              asa=dict(cor='preto', extra=0.1), cauda=dict(comp=0.05, larg=0.01, ponta=0.013, forma='reta', cor='preto'),
              pernas=dict(alt=0.012, r=0.003, cor='cinza', pe=0.016), apoio='galho', apoio_comp=0.12)
    M.capuz(G, 'vermelho', dy=-0.05, dz=0.14, esc=0.95)                               # coroa vermelha
    M.mancha_cabeca(G, 0, -45, (0.75, 0.7, 0.15), 'branco', par=False)       # garganta branca
    for a in (-90, -55):
        M.mancha_corpo(G, a, -0.05, (0.55, 0.28, 0.15), 'preto')             # cinta preta
    M.mancha_corpo(G, -25, -0.12, (0.45, 0.6, 0.18), 'canela')               # flancos canela
    M.mancha_corpo(G, 90, -0.2, (0.4, 0.5, 0.2), 'bege', par=False, k=1.02)  # mancha clara do dorso


L.principal(__file__, construir)
