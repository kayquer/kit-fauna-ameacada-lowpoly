"""Trinta-réis-róseo em pé: dorso cinza muito claro, peito branco com tom rosado, boné preto, bico preto fino de base vermelha, pernas vermelhas e cauda muito longa que passa das asas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Sterna dougallii'
NOME = 'Trinta-réis-róseo'
NOME_EN = 'Roseate tern'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.38


def construir():
    G = M.trinta_reis(0.38, 'preto', pes_cor='vermelho', dorso='cinza_claro', ventre='rosado',
                      asa=dict(cor='cinza_claro', ponta='perola', extra=0.6),
                      cauda=dict(comp=0.38 * 0.5, ponta=0.38 * 0.45 * 0.12))
    p = G['bico_base']
    L.cano(tuple(p + M.Vector((0, 0.003, 0))), tuple(p + M.Vector((0, -0.022, -0.002))), 0.38 * 0.45 * 0.05,
           'vermelho', lados=4)                                     # base vermelha do bico


L.principal(__file__, construir)
