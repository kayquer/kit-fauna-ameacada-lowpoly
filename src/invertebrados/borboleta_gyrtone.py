"""Borboleta-satírida de asas abertas: pardo-acinzentada com linhas prateadas, ocelo preto na ponta da asa anterior e fileira de ocelos pequenos na posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Pampasatyrus gyrtone'
NOME = 'Borboleta'
NOME_EN = 'Gyrtone satyr'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.045


def construir():
    M.borboleta('satirina', 'pardo', 'pardo',
                des_ant=[M.faixa((0.35, -0.5), (0.5, 0.0), 0.04, 'cinza_claro'),
                         M.faixa((0.78, -0.7), (0.86, -0.12), 0.035, 'cinza_claro'),
                         M.ocelo((0.72, -0.5), 0.1, ('preto', 'creme_ventre', 'preto', 'branco'))],
                des_post=[M.faixa((0.5, -0.1), (0.3, 0.7), 0.04, 'cinza_claro'),
                          M.ocelo((0.72, 0.12), 0.07, ('creme_ventre', 'preto', 'branco')),
                          M.ocelo((0.7, 0.32), 0.07, ('creme_ventre', 'preto', 'branco')),
                          M.ocelo((0.58, 0.52), 0.07, ('creme_ventre', 'preto', 'branco'))],
                cor_corpo='marrom_medio')


L.principal(__file__, construir)
