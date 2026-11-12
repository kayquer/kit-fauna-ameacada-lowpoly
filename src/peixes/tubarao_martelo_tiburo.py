"""Tubarão-martelo (de pala) nadando: tubarão-martelo pequeno com a cabeça em forma de pá arredondada (meia-lua lisa, sem entalhes), dorso cinza com pintinhas escuras, olhos nas laterais da pá e dorsal moderada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna tiburo'
NOME = 'Tubarão-martelo'
NOME_EN = 'Bonnethead'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.5


def construir():
    M.cefalofolio('pa', 'cinza', esp=0.06, r_olho=0.018)
    cp = M.tubarao('cinza', est=M.est_martelo(alt=0.13, larg=0.11), olho=False,
                   d1=dict(y=-0.38, base=0.24, alt=0.21, recuo=0.09),
                   d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
                   peitoral=dict(y=-0.6, env=0.22, corda=0.15, queda=20),
                   cauda=dict(sup=0.4, ang_sup=34, inf=0.17, ang_inf=55),
                   branquias=(-0.74, 5, 0.028, 0.45))
    M.pintas(cp, 10, -0.6, 0.3, 0.012, 'cinza_escuro', angs=(20, 160), semente=2)


L.principal(__file__, construir)
