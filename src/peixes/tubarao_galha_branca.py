"""Tubarão-galha-branca nadando: corpo robusto cinza-bronzeado, focinho curto e arredondado, peitorais muito longas em remo e dorsal grande e arredondada, todas com as pontas brancas, como as da cauda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Carcharhinus longimanus'
NOME = 'Tubarão-galha-branca'
NOME_EN = 'Oceanic whitetip shark'
CATEGORIA = 'VU'
TAMANHO_REAL = 3.5


def construir():
    est = M.estacoes(alt=0.16, larg=0.14, focinho=0.16, ponta=0.28, perfil=(0.66, 0.9, 1.0, 0.92, 0.5),
                     r_ped=0.038)
    branca = dict(ponta='branco', f_ponta=0.32)
    M.tubarao('bronze', est=est,
              d1=dict(y=-0.46, base=0.32, alt=0.3, recuo=0.14, arred=True, **branca),
              d2=dict(y=0.3, base=0.08, alt=0.06, recuo=0.04),
              anal=dict(y=0.34, base=0.08, alt=0.06, recuo=0.04, baixo=True, **branca),
              pelvica=dict(y=0.1, env=0.11, corda=0.1, queda=30, xr=0.5, zr=-0.6, **branca),
              peitoral=dict(y=-0.56, env=0.52, corda=0.24, queda=16, recuo=0.22, arred=True, **branca),
              cauda=dict(sup=0.42, ang_sup=36, inf=0.22, ang_inf=55, ponta_sup='branco', ponta_inf='branco',
                         f_ponta=0.35),
              olho=(-0.86, 0.019), branquias=(-0.72, 5, 0.033, 0.45))


L.principal(__file__, construir)
