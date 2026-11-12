"""Apuim-de-cauda-amarela pousado num galho: papagaiinho verde e atarracado de cara dourada, terciárias pardas, bico amarelado e cauda curta e quadrada amarela com a ponta preta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Touit surdus'
NOME = 'Apuim-de-cauda-amarela'
NOME_EN = 'Golden-tailed parrotlet'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.16


def construir():
    G = M.papagaio(0.16, 'verde_papagaio', cauda_frac=0.25, cauda_forma='reta', ventre='verde_limao',
                   bico=dict(cor='bico_amarelo', mand='bico_amarelo'),
                   asa=dict(ponta='verde_escuro', ponta_ini=0.3, faixas=[(-0.05, 0.2, 'bronze')]),
                   cauda=dict(cor='amarelo_ouro', cor_ponta='preto', frac_ponta=0.8, cor_base='verde_papagaio',
                              frac_base=0.25))
    M.mancha_cabeca(G, 35, 0, (0.62, 0.62, 0.15), 'ocre')                  # cara dourada
    M.olhos_por_cima(G)


L.principal(__file__, construir)
