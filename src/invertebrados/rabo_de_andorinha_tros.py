"""Rabo-de-andorinha de asas abertas: preto, com grande mancha cinza-lilás na asa anterior e mancha branca com fileira de pintas rosa na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Parides tros danunciae'
NOME = 'Rabo-de-andorinha'
NOME_EN = 'Tros cattleheart'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.08


def construir():
    rosa = 'invertebrados_rosa_parides'
    M.borboleta('papilio', 'preto', 'preto',
                des_ant=[M.poli([(0.2, -0.22), (0.62, -0.5), (0.72, -0.32), (0.5, -0.04), (0.2, -0.02)],
                                'invertebrados_lilas_cinza')],
                des_post=[M.poli([(0.3, 0.05), (0.55, 0.08), (0.5, 0.3), (0.3, 0.32)], 'branco'),
                          M.ponto((0.7, 0.36), 0.055, rosa), M.ponto((0.64, 0.54), 0.055, rosa),
                          M.ponto((0.5, 0.7), 0.055, rosa), M.ponto((0.32, 0.76), 0.05, rosa),
                          M.ponto((0.15, 0.62), 0.045, rosa)],
                cor_cabeca='invertebrados_vermelho_asa', pernas=6)


L.principal(__file__, construir)
