"""Borboleta Parides de asas abertas: toda preta, asa anterior acinzentada no meio e asa posterior arredondada com fileira de pintas vermelhas e duas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Parides burchellanus'
NOME = 'Borboleta'
NOME_EN = "Burchell's cattleheart"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.08


def construir():
    verm = 'invertebrados_vermelho_asa'
    M.borboleta('papilio', 'preto', 'preto',
                des_ant=[M.poli([(0.3, -0.35), (0.9, -0.7), (0.95, -0.45), (0.6, -0.08), (0.25, -0.05)], 'grafite')],
                des_post=[M.ponto((0.36, 0.3), 0.05, 'branco'), M.ponto((0.5, 0.2), 0.05, 'branco'),
                          M.ponto((0.68, 0.38), 0.065, verm), M.ponto((0.62, 0.56), 0.065, verm),
                          M.ponto((0.46, 0.72), 0.065, verm), M.ponto((0.28, 0.74), 0.06, verm),
                          M.ponto((0.12, 0.58), 0.05, verm)],
                cor_cabeca=verm, pernas=6)


L.principal(__file__, construir)
