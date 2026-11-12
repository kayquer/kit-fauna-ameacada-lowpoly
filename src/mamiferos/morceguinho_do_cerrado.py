"""Morceguinho-do-cerrado de asas abertas: morcego nectarívoro pequeno marrom-escuro de focinho alongado, folha nasal curta, orelhas pequenas e arredondadas e membrana caudal estreita."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Lonchophylla dekeyseri'
NOME = 'Morceguinho-do-cerrado'
NOME_EN = "Dekeyser's nectar bat"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.25


def construir():
    M.morcego('marrom_escuro', 'preto', corpo=0.2, r_corpo=0.04, cab_r=0.035, focinho=0.45, orelha=(0.04, 0.03),
              folha=0.03, cor_folha='marrom_medio', ventre='marrom_medio', cauda=0.04, asa_larga=1.05)


L.principal(__file__, construir)
