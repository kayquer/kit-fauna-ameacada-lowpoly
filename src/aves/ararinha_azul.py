"""Ararinha-azul pousada num galho: arara pequena e esguia toda azul, com a cabeça cinza-azulada mais clara, pele nua cinza-escura em volta do olho e na base do bico, bico preto curvo e cauda muito longa e pontuda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Cyanopsitta spixii'
NOME = 'Ararinha-azul'
NOME_EN = "Spix's macaw"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.56


def construir():
    comp = 0.56 * 0.45 * 0.72
    G = M.papagaio(0.56, 'azul_ararinha', cauda_frac=0.55, cabeca='cinza_ararinha', cab_r=comp * 0.21,
                   larg=comp * 0.27, alt=comp * 0.3,
                   bico=dict(comp=comp * 0.2, r=comp * 0.1, cor='preto', mand='preto'),
                   olho=dict(anel='grafite', anel_r=0.3, cor='amarelo_claro', iris=True),
                   asa=dict(cor='azul_ararinha', ponta='azul_escuro', ponta_ini=0.15, extra=0.22),
                   cauda=dict(cor='azul_ararinha', cor_ponta='azul_escuro', frac_ponta=0.6),
                   pernas=dict(cor='grafite'))
    M.mancha_cabeca(G, 20, -20, (0.4, 0.4, 0.12), 'grafite')          # pele nua na base do bico
    M.olhos_por_cima(G)


L.principal(__file__, construir)
