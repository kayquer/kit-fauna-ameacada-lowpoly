"""Saúva-preta (formiga-cortadeira) em pé: toda preta, cabeça larga em forma de coração com espinhos na nuca, tórax com pares de espinhos e pecíolo de dois nós."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Atta robusta'
NOME = 'Saúva-preta'
NOME_EN = 'Black leafcutter ant'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.015


def construir():
    M.formiga('preto', 'atta', cor_pernas='grafite')
    # pedaço de folha carregado nas mandíbulas
    M.placa([(0.0, -1.0, 0.2), (0.12, -1.08, 0.52), (0.02, -1.12, 0.78), (-0.1, -1.06, 0.6)],
            [(0.015, -1.0, 0.2), (0.135, -1.08, 0.52), (0.035, -1.12, 0.78), (-0.085, -1.06, 0.6)], 'verde')


L.principal(__file__, construir)
