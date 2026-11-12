"""Morcego (Natalus macrourus) de asas abertas: morcego delicado de pelagem amarelo-alaranjada, orelhas em funil, pernas longas e cauda muito comprida dentro de uma membrana caudal enorme."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Natalus macrourus'
NOME = 'Morcego'
NOME_EN = 'Brazilian funnel-eared bat'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    M.morcego('caramelo', 'mamiferos_gerais_membrana', corpo=0.2, r_corpo=0.035, cab_r=0.034, focinho=0.25,
              orelha=(0.06, 0.042), orelha_funil=True, orelha_cor='fulvo', cauda=0.42, ventre='fulvo',
              asa_larga=0.9)


L.principal(__file__, construir)
