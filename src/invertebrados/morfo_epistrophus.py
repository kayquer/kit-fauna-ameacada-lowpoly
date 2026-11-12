"""Morfo de asas abertas: asas largas branco-azuladas, com ponta e borda marrom-escuras e fileira de manchas escuras perto da margem."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Morpho epistrophus nikolajewna'
NOME = 'Morfo'
NOME_EN = 'Epistrophus morpho'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.11


def construir():
    mr = 'marrom_escuro'
    M.borboleta('morfo', mr, mr,
                des_ant=[M.miolo(0.9, 'invertebrados_vidro', (0.0, 0.0)),
                         M.poli([(0.6, -0.9), (1.3, -0.9), (1.2, -0.5), (0.85, -0.55)], mr),
                         M.ponto((0.98, -0.32), 0.045, mr, 5), M.ponto((0.82, -0.12), 0.045, mr, 5)],
                des_post=[M.miolo(0.9, 'invertebrados_vidro', (0.0, 0.0)),
                          M.ponto((0.84, 0.22), 0.045, mr, 5), M.ponto((0.82, 0.46), 0.045, mr, 5),
                          M.ponto((0.62, 0.7), 0.045, mr, 5), M.ponto((0.38, 0.76), 0.045, mr, 5)],
                cor_corpo='marrom_escuro', corpo=1.1)


L.principal(__file__, construir)
