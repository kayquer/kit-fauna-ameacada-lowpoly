"""Pacamã nadando junto ao fundo: bagre muito achatado de cabeça enorme, larga e chata, boca larga com a mandíbula saliente, cor de areia com manchas marrons e cauda arredondada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Lophiosilurus alexandri'
NOME = 'Pacamã'
NOME_EN = 'Pacama catfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.7


def construir():
    c = M.bagre(2.0, 0.17, 0.42, 'peixes_osseos_areia', ventre='bege', cauda_tipo='arredondada',
                cor_nadadeira='peixes_osseos_areia', barb_comp=0.15, olho=0.025, adiposa=False, base_plana=True,
                dorsal_alt=0.8, barb_queixo=False)
    # boca larga com a mandíbula saliente
    zc, rx, rz = c.em(c.y0)
    L.caixa((rx * 2.0, 0.08, 0.04), (0, c.y0 - 0.02, zc - rz * 0.6), 'pardo')
    # manchas marrons de camuflagem
    M.manchas(c, 22, lambda r: (r.uniform(0.04, 0.08), r.uniform(0.05, 0.1), 0.01), 'marrom_medio', -0.85, 0.85,
              ang=(15, 90), seed=6)


L.principal(__file__, construir)
