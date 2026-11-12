"""Fadinha de asas abertas: asas arredondadas lilás-acinzentadas, com borda marrom e fileira de pintinhas escuras perto da margem."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Joiceya praeclarus'
NOME = 'Fadinha'
NOME_EN = 'Joiceya metalmark'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.04


def construir():
    mr = 'marrom_medio'
    M.borboleta('pequena', mr, mr,
                des_ant=[M.miolo(0.88, 'invertebrados_lilas_cinza', (0.04, 0.0)),
                         M.ponto((0.82, -0.5), 0.03, mr, 4), M.ponto((0.8, -0.32), 0.03, mr, 4),
                         M.ponto((0.7, -0.14), 0.03, mr, 4)],
                des_post=[M.miolo(0.88, 'invertebrados_lilas_cinza', (0.04, 0.0)),
                          M.ponto((0.66, 0.2), 0.03, mr, 4), M.ponto((0.64, 0.38), 0.03, mr, 4),
                          M.ponto((0.46, 0.52), 0.03, mr, 4)],
                cor_corpo='marrom_escuro')


L.principal(__file__, construir)
