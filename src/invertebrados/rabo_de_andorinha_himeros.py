"""Rabo-de-andorinha de asas abertas: preto, com faixa amarela larga que cruza as quatro asas, pintas amarelas na borda e caudas longas em espátula."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Heraclides himeros baia'
NOME = 'Rabo-de-andorinha'
NOME_EN = 'Himeros swallowtail'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.09


def construir():
    am = 'amarelo_ouro'
    M.borboleta('papilio', 'preto', 'preto',
                des_ant=[M.faixa((0.12, -0.02), (1.02, -0.7), 0.2, am, 0.1),
                         M.ponto((1.1, -0.62), 0.04, am, 4), M.ponto((1.0, -0.42), 0.04, am, 4),
                         M.ponto((0.82, -0.22), 0.04, am, 4)],
                des_post=[M.faixa((0.04, 0.05), (0.66, 0.3), 0.36, am, 0.26),
                          M.ponto((0.7, 0.5), 0.045, am, 4), M.ponto((0.56, 0.7), 0.045, am, 4),
                          M.ponto((0.34, 0.8), 0.045, am, 4)],
                caudas=[((0.4, 0.8), (0.5, 1.2), 0.12, 'preto')],
                cor_corpo='preto', cor_abdomen='amarelo_ouro', pernas=6)


L.principal(__file__, construir)
