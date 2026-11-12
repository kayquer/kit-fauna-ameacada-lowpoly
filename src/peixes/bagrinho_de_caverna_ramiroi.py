"""Bagrinho-de-caverna (Ituglanis ramiroi) nadando: bagrinho cavernícola alongado branco-rosado sem pigmento, olhos quase ausentes, barbilhões finos no focinho e cauda truncada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Ituglanis ramiroi'
NOME = 'Bagrinho-de-caverna'
NOME_EN = 'Ramiro cave catfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.06


def construir():
    c = M.peixe_pequeno(2.0, 0.15, 0.14, 'peixes_osseos_rosado', ventre='pele_rosa', cauda_tipo='truncada',
                        cor_nadadeira='peixes_osseos_rosado', dorsal_t=(.62, .7), anal_t=(.66, .74), dorsal_h=0.9,
                        anal_h=0.8, olho=0.007, forma='alongado')
    zc, rx, rz = c.em(c.y0)
    M.barbilhoes([((rx * 0.8, c.y0 + 0.02, zc), (rx + 0.16, c.y0 + 0.14, zc - 0.04)),
                  ((rx * 0.5, c.y0 + 0.01, zc + rz * 0.5), (rx + 0.1, c.y0 - 0.03, zc + 0.1))],
                 'peixes_osseos_rosado', r=0.01)


L.principal(__file__, construir)
