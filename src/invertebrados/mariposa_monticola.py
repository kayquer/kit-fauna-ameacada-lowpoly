"""Mariposa-saturnídea de asas abertas: corpo peludo grosso e antenas em pente, asas largas triangulares castanho-alaranjadas com linhas transversais marrons."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Dirphia monticola'
NOME = 'Mariposa'
NOME_EN = 'Dirphia moth'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.08


def construir():
    mr = 'marrom_medio'
    M.borboleta('saturnideo', 'caramelo', 'caramelo',
                des_ant=[M.faixa((0.22, -0.32), (0.4, 0.08), 0.035, mr), M.faixa((0.66, -0.66), (0.66, 0.0), 0.035, mr),
                         M.faixa((0.88, -0.66), (0.78, -0.08), 0.02, 'bege'), M.ponto((0.46, -0.28), 0.03, mr, 4)],
                des_post=[M.faixa((0.46, 0.0), (0.4, 0.6), 0.035, mr), M.miolo(0.92, 'caramelo'),
                          M.faixa((0.7, 0.18), (0.6, 0.52), 0.03, mr)],
                cor_corpo='castanho', antena='pente', cor_antena='marrom_medio', corpo=1.8, pernas=6,
                abdomen=0.55, ang=10)


L.principal(__file__, construir)
