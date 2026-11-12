"""Formiga-gigante (Dinoponera) em pé: enorme e toda preta brilhante, corpo comprido, cabeça estreita com mandíbulas finas e um nó alto no pecíolo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Dinoponera lucida'
NOME = 'Formiga'
NOME_EN = 'Giant ant'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.035


def construir():
    M.formiga('invertebrados_preto_brilho', 'ponerina', cor_pernas='preto', brilho='grafite')


L.principal(__file__, construir)
