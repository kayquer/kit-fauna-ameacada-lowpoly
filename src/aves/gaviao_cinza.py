"""Gavião-cinza macho em pé no chão: gavião esguio cinza de peito cinza, barriga branca barrada de ferrugem, uropígio branco, pontas das asas pretas, cauda longa com faixas escuras e pernas amarelas longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Circus cinereus'
NOME = 'Gavião-cinza'
NOME_EN = 'Cinereous harrier'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.48


def construir():
    comp = 0.48 * 0.55 * 0.7
    G = M.rapina(0.48, 'cinza', cauda_frac=0.45, ventre='branco', ventre_esc=(0.9, 0.75), incl=40, apoio=None,
                 asa=dict(ponta='preto', ponta_ini=0.3), cauda=dict(ang=30),
                 pernas=dict(alt=comp * 0.42, r=comp * 0.03))
    M.calcas(G, 'branco', comp_frac=0.3, r=comp * 0.07)
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.32, (0.55, 0.35, 0.15), 'cinza')              # peito cinza
    for s in (0.1, -0.05, -0.2):
        for a in (-85, -55):
            M.mancha_corpo(G, a, s, (0.25, 0.05, 0.06), 'ferrugem_claro')    # barrado ferrugem
    M.mancha_corpo(G, 90, -0.42, (0.45, 0.35, 0.2), 'branco', par=False, k=1.02)   # uropígio branco
    M.mancha_cabeca(G, 18, -8, (0.25, 0.25, 0.1), 'amarelo_ouro')            # cera amarela
    for f in (0.3, 0.6, 0.88):
        M.faixa_cauda(G, f, f + 0.09, 'grafite')


L.principal(__file__, construir)
