"""Sagui-da-serra-claro de pé nas quatro patas: cabeça e tufos de orelha amarelo-claros, corpo cinza-amarronzado mesclado e cauda longa anelada escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Callithrix flaviceps'
NOME = 'Sagui-da-serra-claro'
NOME_EN = 'Buffy-headed marmoset'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.5


def construir():
    loiro = 'mamiferos_primatas_loiro'
    A = M.primata(corpo=0.22, alt=0.13, larg=0.06, espes=0.064, cabeca=0.062, membro=0.014, cauda_comp=0.48,
                  cauda_r=0.02, cauda_forma='pendente', cauda_faixas=('marrom_escuro', 'mamiferos_primatas_cutia', 5),
                  dorso='mamiferos_primatas_cutia', cab=loiro, rosto='pele_rosa', braco=loiro,
                  antebraco='mamiferos_primatas_cutia', orelha_tam=0)
    M.tufos(A, loiro, tam=1.1)
    M.manchas_dorso(A, 'marrom_escuro', 10, (0.012, 0.03, 0.006), seed=5)


L.principal(__file__, construir)
