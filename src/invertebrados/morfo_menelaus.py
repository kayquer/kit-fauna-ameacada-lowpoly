"""Morfo de asas abertas vistas de cima: asas largas azul-metálico brilhante com borda preta estreita na asa anterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Morpho menelaus eberti'
NOME = 'Morfo'
NOME_EN = 'Menelaus blue morpho'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.14


def construir():
    M.borboleta('morfo', 'preto', 'preto',
                des_ant=[M.miolo(0.8, 'invertebrados_azul_morfo', (0.0, 0.0)),
                         M.ponto((0.98, -0.66), 0.035, 'branco', 5), M.ponto((0.9, -0.55), 0.03, 'branco', 5)],
                des_post=[M.miolo(0.86, 'invertebrados_azul_morfo', (0.0, 0.0))],
                cor_corpo='marrom_escuro', corpo=1.1)


L.principal(__file__, construir)
