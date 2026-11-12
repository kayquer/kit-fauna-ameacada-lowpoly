"""Sagui-da-serra-escuro de pé nas quatro patas: corpo preto mesclado, cabeça preta com mancha clara na testa, tufos de orelha creme em leque e cauda longa anelada de preto e cinza."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callithrix aurita'
NOME = 'Sagui-da-serra-escuro'
NOME_EN = 'Buffy-tufted marmoset'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.5


def construir():
    creme = 'mamiferos_primatas_creme'
    A = M.primata(corpo=0.22, alt=0.13, larg=0.06, espes=0.064, cabeca=0.062, membro=0.014, cauda_comp=0.48,
                  cauda_r=0.02, cauda_forma='pendente', cauda_faixas=('preto', 'cinza', 5),
                  dorso='grafite', cab='preto', rosto='grafite', antebraco='preto', perna='preto', orelha_tam=0)
    M.faixa_testa(A, creme, alt=0.42)
    M.tufos(A, creme, tam=1.15)
    M.manchas_dorso(A, 'mamiferos_primatas_cutia', 10, (0.012, 0.03, 0.006), seed=4)


L.principal(__file__, construir)
