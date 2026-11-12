"""Bagrinho-de-caverna (Ituglanis bambui) nadando: bagrinho cavernícola fino e comprido, despigmentado bege-claro, olhos minúsculos, barbilhões curtos no focinho, dorsal e anal bem recuadas e cauda arredondada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Ituglanis bambui'
NOME = 'Bagrinho-de-caverna'
NOME_EN = 'Bambui cave catfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.08


def construir():
    c = M.peixe_pequeno(2.0, 0.13, 0.13, 'peixes_osseos_palido', cauda_tipo='arredondada',
                        cor_nadadeira='peixes_osseos_palido', dorsal_t=(.66, .74), anal_t=(.7, .78), dorsal_h=1.0,
                        anal_h=0.9, olho=0.012, forma='alongado')
    # cabeça achatada e barbilhões do focinho
    zc, rx, rz = c.em(c.y0)
    M.barbilhoes([((rx * 0.8, c.y0 + 0.02, zc), (rx + 0.12, c.y0 + 0.12, zc - 0.03)),
                  ((rx * 0.5, c.y0 + 0.01, zc + rz * 0.5), (rx + 0.08, c.y0 - 0.02, zc + 0.08))],
                 'peixes_osseos_palido', r=0.01)


L.principal(__file__, construir)
