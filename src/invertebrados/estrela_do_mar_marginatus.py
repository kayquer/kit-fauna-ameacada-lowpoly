"""Estrela-do-mar deitada: cinco braços largos, lisos e achatados, cinza-esverdeada clara com moldura de placas marginais creme bem largas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Astropecten marginatus'
NOME = 'Estrela-do-mar'
NOME_EN = 'Margined sea star'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    pos = M.estrela(5, 1.0, 'invertebrados_coral_verde', larg=0.17, alt=0.05, disco=0.28, cor_borda='creme_ventre',
                    borda=0.1, lados=4)
    for i in range(5):
        p = pos(i, 0.05)
        L.mancha((p[0], p[1], p[2] + 0.004), (0.03, 0.03, 0.008), 'cinza_claro')


L.principal(__file__, construir)
