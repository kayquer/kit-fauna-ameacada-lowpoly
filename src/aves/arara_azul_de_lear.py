"""Arara-azul-de-lear pousada num galho: toda azul-cobalto com a cabeça mais clara, bico preto enorme, pele nua amarela na base do bico e ao redor do olho e cauda longa pontuda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Anodorhynchus leari'
NOME = 'Arara-azul-de-lear'
NOME_EN = "Lear's macaw"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.72


def construir():
    comp = 0.72 * 0.5 * 0.72
    G = M.papagaio(0.72, 'azul_lear', cauda_frac=0.5, cabeca='azul', cab_r=comp * 0.25,
                   bico=dict(comp=comp * 0.3, r=comp * 0.15, cor='preto', mand='preto'),
                   olho=dict(anel='amarelo_claro', anel_r=0.34), asa=dict(ponta='azul_cobalto', ponta_ini=0.2),
                   cauda=dict(cor='azul_cobalto'), pernas=dict(cor='grafite'))
    M.mancha_cabeca(G, 28, -48, (0.5, 0.55, 0.14), 'amarelo_claro')        # pele nua amarela da mandíbula


L.principal(__file__, construir)
