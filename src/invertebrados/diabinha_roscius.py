"""Diabinha (hesperiídeo) de asas abertas: corpo grosso e antenas em gancho, asas marrom-enegrecidas com manchas vermelho-alaranjadas na base e pintas brancas translúcidas na asa anterior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Olafia roscius iphimedia'
NOME = 'Diabinha'
NOME_EN = 'Roscius skipper'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.04


def construir():
    verm = 'invertebrados_vermelho_asa'
    M.borboleta('saltadora', 'marrom_escuro', 'marrom_escuro',
                des_ant=[M.poli([(0.03, -0.1), (0.3, -0.36), (0.36, -0.02), (0.08, 0.04)], verm),
                         M.ponto((0.6, -0.42), 0.04, 'branco', 4), M.ponto((0.66, -0.3), 0.04, 'branco', 4),
                         M.ponto((0.78, -0.56), 0.03, 'branco', 4)],
                des_post=[M.poli([(0.04, -0.02), (0.3, -0.04), (0.3, 0.24), (0.06, 0.24)], verm)],
                cor_corpo='marrom_escuro', cor_cabeca=verm, antena='gancho', corpo=1.6, pernas=6, abdomen=0.55)


L.principal(__file__, construir)
