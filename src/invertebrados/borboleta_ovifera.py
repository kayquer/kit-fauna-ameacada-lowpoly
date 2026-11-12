"""Borboleta-riodinídea de asas abertas: preta aveludada, com barra laranja transversal no meio da asa anterior e barra laranja comprida na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Panara ovifera'
NOME = 'Borboleta'
NOME_EN = 'Ovifera metalmark'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.045


def construir():
    lar = 'invertebrados_laranja_asa'
    M.borboleta('pequena', 'preto', 'preto',
                des_ant=[M.faixa((0.52, -0.5), (0.6, -0.16), 0.12, lar)],
                des_post=[M.faixa((0.1, 0.1), (0.66, 0.16), 0.12, lar, 0.1)],
                cor_corpo='preto')


L.principal(__file__, construir)
