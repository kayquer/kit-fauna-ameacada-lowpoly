"""Egla andando: pequeno crustáceo de água doce marrom, carapaça alongada e achatada com rostro pontudo, abdome curto dobrado e quelípodos longos e finos para a frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Aegla rossiana'
NOME = 'Egla'
NOME_EN = 'Rossiana aeglid crab'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.06


def construir():
    M.egla('invertebrados_egla', 'invertebrados_egla_escura', palma=0.9, garra_comp=1.05)


L.principal(__file__, construir)
