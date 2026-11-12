"""Cascudo (Hemiancistrus megalopteryx) nadando junto ao fundo: cascudo pardo com pintas escuras, dorsal enorme em vela pintada, peitorais com espinho e cauda de lobos alaranjados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hemiancistrus megalopteryx'
NOME = 'Cascudo'
NOME_EN = 'Sailfin armored catfish'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.3


def construir():
    c = M.cascudo(2.0, 0.24, 0.27, 'marrom_medio', cor_nadadeira='castanho', dorsal_alt=2.0, dorsal_comp=0.36,
                  cauda_tipo='forcada', boca_cor='marrom_escuro', iris='bege')
    # lobos alaranjados da cauda
    M.cauda(c, 'forcada', 0.5, 0.28, 'laranja', esp=0.02)
    # pintas escuras no corpo e na vela
    M.manchas(c, 22, (0.03, 0.03, 0.01), 'marrom_escuro', -0.85, 0.8, ang=(0, 90), seed=4)
    y0 = c.y0
    for i in range(6):
        y = y0 + 0.66 + i * 0.1
        L.par(L.mancha, (0.012, y, c.topo(y) + 0.12 + 0.1 * (i % 2)), (0.006, 0.025, 0.025), 'marrom_escuro')


L.principal(__file__, construir)
