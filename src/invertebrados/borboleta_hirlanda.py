"""Borboleta-pierídea de asas abertas: amarela, com nervuras pretas, ponta da asa anterior preta e borda alaranjada na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Cunizza hirlanda planasia'
NOME = 'Borboleta'
NOME_EN = 'Hirlanda white'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.06


def construir():
    am = 'amarelo_ouro'
    M.borboleta('ninfalida', am, 'invertebrados_laranja_asa',
                des_ant=[M.veias('preto', 0.022),
                         M.poli([(0.7, -0.8), (1.15, -0.8), (1.1, -0.36), (0.88, -0.3)], 'preto')],
                des_post=[M.miolo(0.84, am, (0.04, 0.0)), M.veias('preto', 0.02)],
                cor_corpo='preto', pernas=6)


L.principal(__file__, construir)
