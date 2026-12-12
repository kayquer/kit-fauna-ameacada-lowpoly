"""Jacutinga em pé no chão: cracídeo preto-lustroso de topete branco arrepiado, grande mancha branca na asa, face nua branco-azulada, barbela vermelha e azul pendurada na garganta e pernas vermelhas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Aburria jacutinga'
NOME = 'Jacutinga'
NOME_EN = 'Black-fronted piping guan'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.72


def construir():
    G = M.cracideo(0.72, 'preto', cabeca='preto', pesc_cor='preto', bico=dict(cor='azul_celeste'),
                   asa=dict(cor='preto', faixas=[(-0.2, 0.22, 'branco')]), pernas=dict(cor='vermelho'))
    M.crista(G, 'branco', comp=1.6, alt=1.1, pontas=3, el=70, frente=-0.4)   # topete branco
    M.mancha_cabeca(G, 55, 8, (0.55, 0.8, 0.12), 'pele_azulada')           # face nua branco-azulada
    M.barbela(G, 'vermelho', comp=1.1, larg=0.4)
    M.mancha_cabeca(G, 0, -62, (0.3, 0.35, 0.3), 'azul', par=False)       # parte azul da barbela
    M.olhos_por_cima(G)


L.principal(__file__, construir)
