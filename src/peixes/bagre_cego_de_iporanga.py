"""Bagre-cego-de-iporanga nadando: bagrinho cavernícola amarelo-claro despigmentado, sem olhos visíveis, barbilhões muito longos, adiposa comprida e cauda forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Pimelodella kronei'
NOME = 'Bagre-cego-de-iporanga'
NOME_EN = 'Iporanga blind catfish'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    c = M.bagre(2.0, 0.2, 0.2, 'peixes_osseos_palido', ventre='creme_ventre', cor_nadadeira='peixes_osseos_palido',
                barb_comp=1.0, olho=None, adiposa=False, dorsal_alt=1.1, barb_cor='peixes_osseos_palido')
    # adiposa comprida
    y0 = c.y0
    M.dorsal(c, [(y0 + 1.1, 0), (y0 + 1.16, 0.08), (y0 + 1.7, 0.07), (y0 + 1.75, 0)], 'peixes_osseos_palido')


L.principal(__file__, construir)
