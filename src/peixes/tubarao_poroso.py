"""Tubarão-poroso nadando: tubarão pequeno cinza-escuro de ventre claro, focinho longo, segunda dorsal pequena sobre o fim da anal e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus porosus'
NOME = 'Tubarão-poroso'
NOME_EN = 'Smalltail shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.5


def construir():
    est = M.estacoes(alt=0.14, larg=0.12, focinho=0.24, ponta=0.05, r_ped=0.032)
    M.tubarao('cinza_escuro', est=est,
              d1=dict(y=-0.36, base=0.26, alt=0.23, recuo=0.1),
              d2=dict(y=0.34, base=0.06, alt=0.045, recuo=0.03),
              anal=dict(y=0.28, base=0.11, alt=0.07, recuo=0.05, baixo=True),
              peitoral=dict(y=-0.55, env=0.28, corda=0.18, queda=22),
              cauda=dict(sup=0.34, ang_sup=34, inf=0.15, ang_inf=55, larg=0.1),
              olho=(-0.84, 0.019), branquias=(-0.7, 5, 0.03, 0.45))


L.principal(__file__, construir)
