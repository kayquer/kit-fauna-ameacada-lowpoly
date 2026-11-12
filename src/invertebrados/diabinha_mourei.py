"""Diabinha (hesperiídeo) de asas abertas: corpo grosso e antenas em gancho, asa anterior marrom com faixa de manchas brancas e asa posterior ocre de borda marrom."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Drephalys mourei'
NOME = 'Diabinha'
NOME_EN = "Moure's skipper"
CATEGORIA = 'CR'
TAMANHO_REAL = 0.05


def construir():
    M.borboleta('saltadora', 'invertebrados_marrom_asa', 'invertebrados_marrom_asa',
                des_ant=[M.faixa((0.42, -0.56), (0.62, -0.12), 0.14, 'creme_ventre', 0.1),
                         M.ponto((0.82, -0.58), 0.035, 'creme_ventre', 4),
                         M.ponto((0.76, -0.48), 0.03, 'creme_ventre', 4)],
                des_post=[M.miolo(0.75, 'invertebrados_ocre', (0.04, 0.0))],
                cor_corpo='marrom_medio', cor_cabeca='invertebrados_laranja_asa', antena='gancho', corpo=1.6,
                pernas=6, abdomen=0.55)


L.principal(__file__, construir)
