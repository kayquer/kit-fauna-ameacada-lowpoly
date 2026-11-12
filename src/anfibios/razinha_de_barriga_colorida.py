"""Rãzinha-de-barriga-colorida sentada: dorso castanho-avermelhado liso com linha fina branca nos flancos, lábio claro e barriga laranja com manchas pretas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Paratelmatobius lutzii'
NOME = 'Rãzinha-de-barriga-colorida'
NOME_EN = "Lutz's frog"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.025


def construir():
    A = M.sapo('anfibios_castanho', 'laranja_vivo', iris='anfibios_iris', larg=0.95, pernas=1.1, postura=0.2)
    M.faixa(A, 25, -0.36, 0.34, 'branco', larg=0.014, n=4, fora=0.025)
    M.faixa(A, -15, -0.5, -0.3, 'creme_ventre', larg=0.02, n=3)
    M.faixa(A, -22, -0.3, 0.3, 'laranja_vivo', larg=0.05, n=4)
    M.pintas(A, 8, 'preto', semente=18, tam=(0.025, 0.025), ang=(-35, -15), y=(-0.25, 0.25), fora=0.03)
    M.pintas(A, 8, 'preto', semente=19, tam=(0.025, 0.025), ang=(195, 215), y=(-0.25, 0.25), fora=0.03)

L.principal(__file__, construir)
