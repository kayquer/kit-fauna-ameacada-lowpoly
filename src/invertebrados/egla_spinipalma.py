"""Egla andando: crustáceo de água doce marrom-escuro, carapaça alongada com rostro pontudo e mãos dos quelípodos grossas com fileira de espinhos no dorso."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Aegla spinipalma'
NOME = 'Egla'
NOME_EN = 'Spiny-palm aeglid crab'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.06


def construir():
    M.egla('invertebrados_egla_escura', 'preto', palma=1.3, espinhos=4)


L.principal(__file__, construir)
