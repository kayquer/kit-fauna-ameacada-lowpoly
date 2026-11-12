"""Uiraçu-falso pousado num galho: águia esguia de cabeça e peito cinza-claros com uma crista pontuda única, ventre branco levemente barrado, dorso escuro, cauda longa com faixas e pernas amarelas compridas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Morphnus guianensis'
NOME = 'Uiraçu-falso'
NOME_EN = 'Crested eagle'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    comp = 0.85 * 0.55 * 0.7
    G = M.rapina(0.85, 'cinza_ardosia', cauda_frac=0.45, ventre='branco', ventre_esc=(0.9, 0.75),
                 cabeca='cinza_claro', cab_r=comp * 0.2, asa=dict(ponta='preto', ponta_ini=0.25),
                 cauda=dict(cor='grafite'), pernas=dict(alt=comp * 0.3, r=comp * 0.04),
                 apoio_r=comp * 0.07, apoio_comp=comp * 1.3)
    M.calcas(G, 'branco', comp_frac=0.4)
    M.crista(G, 'grafite', comp=1.3, alt=1.0, pontas=1, el=80, frente=0.0)   # crista única pontuda
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.3, (0.55, 0.35, 0.15), 'cinza_claro')         # peito cinza-claro
    for s, a in ((0.05, -80), (-0.1, -60), (0.0, -45), (-0.15, -85)):
        M.mancha_corpo(G, a, s, (0.22, 0.06, 0.06), 'pardo')                 # barrado fino do ventre
    for f in (0.2, 0.5, 0.8):
        M.faixa_cauda(G, f, f + 0.12, 'cinza_claro')


L.principal(__file__, construir)
