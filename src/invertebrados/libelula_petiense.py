"""Donzelinha pousada de asas abertas para os lados: tórax preto com faixas amarelas, olhos separados e abdome fino preto com a ponta alaranjada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Heteragrion petiense'
NOME = 'Libélula'
NOME_EN = 'Petiense flatwing'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.05


def construir():
    M.libelula('preto', 'preto', 'marrom_escuro', comp=1.5, olhos_juntos=False, grosso=0.85,
               envergadura=1.7, cor_ponta='laranja', aneis=[(0.75, 'laranja')])
    L.par(L.mancha, (0.045, -0.32, 0.16), (0.01, 0.07, 0.03), 'amarelo_ouro', rot=(0, 0, 20))


L.principal(__file__, construir)
