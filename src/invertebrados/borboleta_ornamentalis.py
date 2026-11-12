"""Borboleta-coruja de asas abertas: grande, marrom, com faixa ocre oblíqua na asa anterior, margem creme e grande ocelo preto de anel amarelo na asa posterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Orobrassolis ornamentalis'
NOME = 'Borboleta'
NOME_EN = 'Ornamental owl butterfly'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.08


def construir():
    M.borboleta('satirina', 'bege', 'bege',
                des_ant=[M.miolo(0.9, 'invertebrados_marrom_asa', (0.0, 0.0)),
                         M.faixa((0.42, -0.6), (0.72, -0.04), 0.16, 'invertebrados_ocre', 0.12),
                         M.ponto((0.86, -0.56), 0.035, 'branco', 4)],
                des_post=[M.miolo(0.9, 'invertebrados_marrom_asa', (0.0, 0.0)),
                          M.ocelo((0.56, 0.4), 0.16, ('preto', 'amarelo_ouro', 'preto', 'branco'))],
                cor_corpo='marrom_medio', corpo=1.3)


L.principal(__file__, construir)
