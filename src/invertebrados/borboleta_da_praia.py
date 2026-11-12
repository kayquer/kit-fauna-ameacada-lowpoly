"""Borboleta-da-praia de asas abertas: preta, com faixa branca larga na asa anterior, mancha branca e pintas rosa-vermelhas na posterior recortada de cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Parides ascanius'
NOME = 'Borboleta-da-praia'
NOME_EN = 'Fluminense swallowtail'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.08


def construir():
    rosa = 'invertebrados_rosa_parides'
    M.borboleta('papilio', 'preto', 'preto',
                des_ant=[M.faixa((0.42, -0.62), (0.36, 0.02), 0.22, 'branco', 0.3)],
                des_post=[M.faixa((0.08, 0.05), (0.5, 0.3), 0.3, 'branco', 0.22),
                          M.ponto((0.66, 0.42), 0.06, rosa), M.ponto((0.56, 0.62), 0.06, rosa),
                          M.ponto((0.38, 0.74), 0.06, rosa), M.ponto((0.2, 0.72), 0.05, rosa)],
                caudas=[((0.42, 0.8), (0.48, 1.02), 0.08, 'preto')],
                cor_cabeca='invertebrados_vermelho_asa', pernas=6)


L.principal(__file__, construir)
