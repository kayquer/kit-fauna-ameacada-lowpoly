"""Borboleta-satírida de asas abertas: marrom-escura, com mancha laranja e ocelo preto de pupila branca na asa anterior e faixa laranja com ocelo na posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Pampasatyrus glaucope'
NOME = 'Borboleta'
NOME_EN = 'Glaucope satyr'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.045


def construir():
    lar = 'invertebrados_laranja_asa'
    M.borboleta('satirina', 'invertebrados_marrom_asa', 'invertebrados_marrom_asa',
                des_ant=[M.poli([(0.5, -0.62), (0.86, -0.66), (0.9, -0.3), (0.6, -0.2)], lar),
                         M.ocelo((0.74, -0.5), 0.09, ('preto', 'branco'))],
                des_post=[M.faixa((0.62, 0.0), (0.4, 0.66), 0.16, lar, 0.12),
                          M.ocelo((0.6, 0.2), 0.06, ('preto', 'branco'))],
                cor_corpo='marrom_escuro')


L.principal(__file__, construir)
