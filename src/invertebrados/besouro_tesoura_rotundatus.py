"""Besouro-tesoura pequeno em pé: todo preto brilhante, élitros curtos e arredondados, pronoto largo e mandíbulas curtas curvadas para dentro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Altitatiayus rotundatus'
NOME = 'Besouro-tesoura'
NOME_EN = 'Itatiaia stag beetle'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.025


def construir():
    M.besouro_lucanideo('invertebrados_preto_brilho', mand=0.8, cor_pernas='marrom_escuro', elitro=0.72, largo=1.12)
    L.mancha((0.08, 0.2, 0.42), (0.05, 0.1, 0.01), 'grafite', rot=(0, -15, 0))   # reflexo


L.principal(__file__, construir)
