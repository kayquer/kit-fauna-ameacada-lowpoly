"""Rabo-de-andorinha de asas abertas: preto, com dois riscos creme do meio à ponta da asa anterior e asa posterior recortada com mancha carmim e lúnulas vermelhas na borda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Parides bunichus chamissonia'
NOME = 'Rabo-de-andorinha'
NOME_EN = 'Bunichus cattleheart'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.08


def construir():
    verm = 'invertebrados_vermelho_asa'
    M.borboleta('papilio', 'preto', 'preto',
                des_ant=[M.faixa((0.3, -0.3), (0.95, -0.72), 0.05, 'invertebrados_creme_asa', 0.03),
                         M.faixa((0.35, -0.2), (0.95, -0.55), 0.05, 'invertebrados_creme_asa', 0.03)],
                des_post=[M.faixa((0.1, 0.1), (0.42, 0.3), 0.2, 'carmim', 0.14),
                          M.ponto((0.7, 0.4), 0.06, verm, 4), M.ponto((0.62, 0.58), 0.06, verm, 4),
                          M.ponto((0.46, 0.74), 0.06, verm, 4), M.ponto((0.28, 0.78), 0.05, verm, 4)],
                caudas=[((0.62, 0.68), (0.7, 0.86), 0.07, 'preto')],
                cor_cabeca=verm, pernas=6)


L.principal(__file__, construir)
