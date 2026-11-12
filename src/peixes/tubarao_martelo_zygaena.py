"""Tubarão-martelo nadando: cefalofólio largo com a borda da frente lisa e curva, sem o entalhe do meio, olhos nas pontas, dorso cinza-oliva escuro e dorsal moderada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Sphyrna zygaena'
NOME = 'Tubarão-martelo'
NOME_EN = 'Smooth hammerhead'
CATEGORIA = 'CR'
TAMANHO_REAL = 4.0


def construir():
    M.cefalofolio('liso', 'cinza_escuro')
    M.tubarao('cinza_escuro', est=M.est_martelo(alt=0.14, larg=0.125), olho=False,
              d1=dict(y=-0.4, base=0.26, alt=0.25, recuo=0.1),
              d2=dict(y=0.32, base=0.08, alt=0.055, recuo=0.04),
              peitoral=dict(y=-0.58, env=0.26, corda=0.16, queda=18, ponta='ponta_escura', f_ponta=0.2),
              cauda=dict(sup=0.44, ang_sup=36, inf=0.2, ang_inf=55),
              branquias=(-0.74, 5, 0.03, 0.5))


L.principal(__file__, construir)
