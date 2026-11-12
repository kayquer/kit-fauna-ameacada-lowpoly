"""Beija-flor-de-gravata-vermelha macho pousado num raminho: verde-dourado com máscara preta, testa verde brilhante, "gravata" vermelho-alaranjada no meio da garganta, colar branco no peito e cauda acobreada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Augastes lumachella'
NOME = 'Beija-flor-de-gravata-vermelha'
NOME_EN = 'Hooded visorbearer'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    G = M.beija_flor(0.1, 'esmeralda', bico_comp=0.2, ventre='verde_papagaio')
    M.mancha_cabeca(G, 55, -5, (0.75, 0.9, 0.16), 'preto')                   # máscara preta
    M.mancha_cabeca(G, 0, -40, (0.75, 0.8, 0.16), 'preto', par=False)
    M.mancha_cabeca(G, 0, -48, (0.3, 0.95, 0.2), 'laranja_vivo', par=False, ao_longo=(0, 0, -1))   # gravata
    M.mancha_cabeca(G, 0, 30, (0.55, 0.45, 0.14), 'verde_limao', par=False)  # testa brilhante
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.42, (0.5, 0.25, 0.15), 'branco')              # colar branco
    M.olhos_por_cima(G)


L.principal(__file__, construir)
