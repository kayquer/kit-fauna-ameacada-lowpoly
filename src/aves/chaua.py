"""Chauá pousado num galho: papagaio verde com a coroa vermelha, loros alaranjados, bochechas azuladas, bico claro, espelho vermelho na asa e cauda curta de ponta amarelo-esverdeada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Amazona rhodocorytha'
NOME = 'Chauá'
NOME_EN = 'Red-browed amazon'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.35


def construir():
    G = M.papagaio(0.35, 'verde_folha', cauda_frac=0.3, cauda_forma='reta', ventre='verde_papagaio',
                   bico=dict(cor='bico_claro', mand='bico_claro'),
                   asa=dict(ponta='azul_escuro', ponta_ini=0.38, faixas=[(0.05, 0.32, 'vermelho')]),
                   cauda=dict(cor_ponta='verde_limao', frac_ponta=0.7))
    M.capuz(G, 'vermelho', dy=-0.12, dz=0.2, esc=0.97)                       # coroa vermelha
    M.mancha_cabeca(G, 38, 8, (0.42, 0.4, 0.12), 'laranja')                 # loros
    M.mancha_cabeca(G, 55, -32, (0.62, 0.62, 0.15), 'azul_violeta')         # bochecha azulada
    M.mancha_cabeca(G, 0, -55, (0.6, 0.5, 0.14), 'azul_violeta', par=False)
    M.olhos_por_cima(G)


L.principal(__file__, construir)
