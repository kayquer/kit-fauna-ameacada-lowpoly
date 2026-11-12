"""Borboleta-folha de asas abertas: preta aveludada, com faixa vermelha larga da base à borda da asa anterior e barra vermelha na margem da asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Polygrapha suprema'
NOME = 'Borboleta'
NOME_EN = 'Supreme leafwing'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.07


def construir():
    verm = 'invertebrados_vermelho_asa'
    M.borboleta('caraxine', 'preto', verm,
                des_ant=[M.faixa((0.12, -0.3), (1.0, -0.58), 0.16, verm, 0.26)],
                des_post=[M.miolo(0.8, 'preto', (0.0, -0.05))],
                cor_corpo='preto', corpo=1.2)


L.principal(__file__, construir)
