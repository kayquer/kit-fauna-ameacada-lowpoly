"""Fadinha pequena de asas abertas: marrom-acastanhada, com borda mais escura e duas linhas finas claras cruzando as asas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Petrocerus catiena'
NOME = 'Fadinha'
NOME_EN = 'Catiena metalmark'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.03


def construir():
    M.borboleta('pequena', 'marrom_medio', 'marrom_medio',
                des_ant=[M.miolo(0.86, 'castanho', (0.04, 0.0)),
                         M.faixa((0.35, -0.42), (0.5, 0.04), 0.03, 'bege'),
                         M.faixa((0.62, -0.58), (0.72, -0.08), 0.03, 'bege')],
                des_post=[M.miolo(0.86, 'castanho', (0.04, 0.0)),
                          M.faixa((0.45, -0.06), (0.25, 0.58), 0.03, 'bege'),
                          M.faixa((0.66, 0.1), (0.44, 0.6), 0.03, 'bege')],
                cor_corpo='marrom_escuro')


L.principal(__file__, construir)
