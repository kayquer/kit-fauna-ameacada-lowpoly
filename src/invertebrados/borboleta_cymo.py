"""Borboleta-itomíinea de asas abertas: asas transparentes com nervuras pretas, borda marrom-alaranjada, faixa laranja na margem interna e pintas brancas na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Mcclungia cymo fallens'
NOME = 'Borboleta'
NOME_EN = 'Cymo clearwing'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.05


def construir():
    vd, mr, lar = 'invertebrados_vidro', 'invertebrados_marrom_asa', 'invertebrados_laranja_asa'
    M.borboleta('longa', mr, mr,
                des_ant=[M.miolo(0.84, vd, (0.04, 0.0)), M.veias(mr, 0.02),
                         M.faixa((0.08, 0.0), (0.6, -0.06), 0.08, lar, 0.05),
                         M.ponto((1.04, -0.54), 0.03, 'branco', 4), M.ponto((0.96, -0.44), 0.03, 'branco', 4)],
                des_post=[M.miolo(0.82, vd, (0.04, 0.0)), M.veias(mr, 0.02),
                          M.faixa((0.5, 0.48), (0.66, 0.32), 0.06, lar)],
                cor_corpo='marrom_escuro')


L.principal(__file__, construir)
