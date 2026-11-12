"""Borboleta-azul de asas abertas: pequena satírida azul-clara, com linhas marrons transversais e ocelo preto de anel laranja na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Euptychia boulleti'
NOME = 'Borboleta-azul'
NOME_EN = "Boullet's satyr"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.04


def construir():
    mr = 'marrom_medio'
    M.borboleta('satirina', 'azul_celeste', 'azul_celeste',
                des_ant=[M.faixa((0.28, -0.46), (0.46, 0.02), 0.04, mr), M.faixa((0.56, -0.64), (0.7, -0.02), 0.04, mr),
                         M.faixa((0.84, -0.66), (0.92, -0.18), 0.03, mr)],
                des_post=[M.faixa((0.4, -0.1), (0.22, 0.7), 0.04, mr), M.faixa((0.64, 0.0), (0.42, 0.72), 0.04, mr),
                          M.ocelo((0.68, 0.36), 0.08, ('invertebrados_laranja_asa', 'preto', 'branco'))],
                cor_corpo='marrom_medio')


L.principal(__file__, construir)
