"""Rãzinha-do-folhiço-da-ilha sentada: dorso pardo-alaranjado verrucoso com manchas castanho-escuras, faixa escura entre os olhos e barras nas pernas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Ischnocnema manezinho'
NOME = 'Rãzinha-do-folhiço-da-ilha'
NOME_EN = "Manezinho frog"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('anfibios_castanho_claro', 'bege', iris='anfibios_iris', pernas=1.05, focinho=0.02, postura=0.2)
    M.pintas(A, 12, 'marrom_escuro', semente=6, tam=(0.035, 0.04))
    M.granulos(A, 10, 'anfibios_ocre', semente=2, tam=0.016)
    M.faixa(A, 90, -0.36, -0.28, 'marrom_escuro', larg=0.06, n=2)
    M.manchas_membros(A, 'marrom_escuro')

L.principal(__file__, construir)
