"""Cação-quati nadando: cação cinza-pardo de focinho muito comprido, achatado e pontudo como uma espátula, olhos pequenos, peitorais largas em forma de remo e primeira dorsal recuada sobre o fim das peitorais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402,F401
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Isogomphodon oxyrhynchus'
NOME = 'Cação-quati'
NOME_EN = 'Daggernose shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.5


def construir():
    est = M.estacoes(alt=0.14, larg=0.13, focinho=0.36, ponta=0.12, perfil=(0.42, 0.78, 1.0, 0.9, 0.5),
                     r_ped=0.035)
    # focinho achatado: as duas primeiras estações ficam largas e baixas (espátula vista de cima)
    est = [(y, z, rx * (1.25 if i < 2 else 1.0), rz * (0.45 if i < 2 else 0.8 if i == 2 else 1.0))
           for i, (y, z, rx, rz) in enumerate(est)]
    M.tubarao('bronze', est=est,
              d1=dict(y=-0.2, base=0.22, alt=0.2, recuo=0.1),
              d2=dict(y=0.24, base=0.13, alt=0.09, recuo=0.05),
              anal=dict(y=0.24, base=0.12, alt=0.08, recuo=0.05, baixo=True),
              peitoral=dict(y=-0.44, env=0.34, corda=0.26, queda=18),
              cauda=dict(sup=0.4, ang_sup=32, inf=0.17, ang_inf=55),
              olho=(-0.6, 0.012), branquias=(-0.52, 5, 0.03, 0.45))


L.principal(__file__, construir)
