"""Atobá-de-pé-vermelho (forma branca) pousado num galho: corpo branco, penas de voo pretas, bico cônico azul-claro com pele rosada na base, pele azul ao redor do olho, cauda pontuda e pés vermelhos com membranas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Sula sula'
NOME = 'Atobá-de-pé-vermelho'
NOME_EN = 'Red-footed booby'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.7


def construir():
    G = M.ave(comp=0.3, larg=0.08, alt=0.085, incl=28, dorso='branco', cabeca='branco', cab_r=0.052,
              cab_esc=(0.9, 1.15, 0.95), pescoco=0.06, pesc_ang=50,
              bico=dict(comp=0.1, r=0.022, ang=14, cor='azul_bico'), olho=dict(anel='azul_celeste', anel_r=0.3),
              asa=dict(cor='branco', ponta='preto', ponta_ini=0.0, extra=0.32),
              cauda=dict(comp=0.2, larg=0.025, ponta=0.035, forma='cunha', cor='branco', ang=35),
              pernas=dict(alt=0.035, r=0.011, cor='vermelho', pe=0.075), apoio='galho', apoio_comp=0.3)
    M.mancha_cabeca(G, 22, -15, (0.38, 0.4, 0.1), 'pele_rosa')       # pele rosada na base do bico


L.principal(__file__, construir)
