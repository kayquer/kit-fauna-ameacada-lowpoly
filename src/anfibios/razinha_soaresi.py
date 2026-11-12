"""Rãzinha sentada: dorso castanho, linha creme do focinho à virilha separando os flancos castanho-escuros, lábio claro e pernas com barras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Physalaemus soaresi'
NOME = 'Rãzinha'
NOME_EN = "Soares's dwarf frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.03


def construir():
    A = M.sapo('castanho', 'creme_ventre', iris='anfibios_iris', larg=1.0, pernas=1.05, postura=0.3)
    M.faixa(A, 32, -0.5, 0.34, 'creme_ventre', larg=0.016, n=5)
    M.faixa(A, 6, -0.36, 0.34, 'marrom_escuro', larg=0.05, n=4)
    M.faixa(A, -15, -0.5, -0.3, 'creme_ventre', larg=0.02, n=3)
    M.manchas_membros(A, 'marrom_escuro')

L.principal(__file__, construir)
