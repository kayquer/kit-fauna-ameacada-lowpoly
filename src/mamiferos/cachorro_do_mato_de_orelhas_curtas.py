"""Cachorro-do-mato-de-orelhas-curtas em pé: canídeo cinza-escuro quase preto de focinho longo e fino, orelhas curtas e arredondadas, pernas delgadas e cauda preta e peluda."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Atelocynus microtis'
NOME = 'Cachorro-do-mato-de-orelhas-curtas'
NOME_EN = 'Short-eared dog'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.3


def construir():
    M.canideo('grafite', ventre='marrom_medio', comp=0.8, alt=0.36, rx=0.11, rz=0.125, perna_r=0.03, cab_r=0.08,
              cab_comp=0.3, focinho=0.58, r_focinho=0.03, orelha=(0.05, 0.035), orelha_tipo='redonda',
              cor_orelha='grafite', cauda_comp=0.36, cauda_r=0.05, cauda_ponta='preto', cauda_ang=45,
              cauda_curva=5, cor_perna='preto', pescoco=(0.12, 30), r_pescoco=0.065, cab_ang=10)


L.principal(__file__, construir)
