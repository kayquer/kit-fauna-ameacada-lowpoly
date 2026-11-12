"""Fadinha (licenídeo) bem pequena de asas abertas: cinza-azulada com borda cinza-escura, pintinha preta e caudinha fina na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Magnastigma julia'
NOME = 'Fadinha'
NOME_EN = 'Julia hairstreak'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.025


def construir():
    M.borboleta('pequena', 'grafite', 'grafite',
                des_ant=[M.miolo(0.84, 'invertebrados_lilas_cinza', (0.04, 0.0)),
                         M.ponto((0.5, -0.3), 0.05, 'grafite', 4, (1, 1.8))],
                des_post=[M.miolo(0.84, 'invertebrados_lilas_cinza', (0.04, 0.0)),
                          M.ponto((0.5, 0.52), 0.04, 'preto', 4)],
                caudas=[((0.42, 0.62), (0.46, 0.84), 0.025, 'grafite')],
                cor_corpo='grafite', pernas=6, cor_antena='preto')


L.principal(__file__, construir)
