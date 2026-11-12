"""Cascudo (Scobinancistrus aureatus) nadando junto ao fundo: corpo achatado marrom-escuro coberto de pintas amarelo-douradas, grande dorsal em vela e cauda com bordas amarelas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Scobinancistrus aureatus'
NOME = 'Cascudo'
NOME_EN = 'Sunshine pleco'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    c = M.cascudo(2.0, 0.26, 0.3, 'peixes_osseos_cascudo', cor_nadadeira='peixes_osseos_cascudo', boca_cor='grafite')
    # cauda com bordas amarelas (cauda amarela por trás da escura)
    M.cauda(c, 'truncada', 0.54, 0.3, 'amarelo_ouro', esp=0.02)
    M.cauda(c, 'truncada', 0.42, 0.22, 'peixes_osseos_cascudo', esp=0.035)
    # pintas amarelas densas
    M.manchas(c, 46, (0.022, 0.022, 0.008), 'amarelo_ouro', -0.9, 0.85, ang=(-20, 90), seed=7)


L.principal(__file__, construir)
