"""Jandaia-amarela pousada num galho: corpo amarelo-ouro com cara e barriga alaranjadas, asas com penas de voo verdes e azuis, cauda longa oliva de ponta azul e bico preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Aratinga solstitialis'
NOME = 'Jandaia-amarela'
NOME_EN = 'Sun parakeet'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    G = M.papagaio(0.30, 'amarelo_ouro', ventre='laranja_vivo', ventre_esc=(0.88, 0.72),
                   bico=dict(cor='preto', mand='preto'), olho=dict(anel='branco', anel_r=0.28),
                   asa=dict(ponta='verde_papagaio', ponta_ini=0.05, faixas=[(0.38, 0.72, 'azul_cobalto')]),
                   cauda=dict(cor='verde_oliva', cor_ponta='azul', frac_ponta=0.72))
    M.mancha_cabeca(G, 40, -5, (0.75, 0.85, 0.14), 'laranja_vivo')   # cara alaranjada
    M.mancha_cabeca(G, 0, 30, (0.7, 0.6, 0.14), 'laranja_vivo', par=False)
    M.olhos_por_cima(G)


L.principal(__file__, construir)
