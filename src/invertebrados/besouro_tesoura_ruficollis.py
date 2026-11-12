"""Besouro-tesoura em pé: élitros pretos, pronoto vermelho-escuro bem marcado, cabeça preta com mandíbulas curvas em tesoura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Altitatiayus ruficollis'
NOME = 'Besouro-tesoura'
NOME_EN = 'Red-necked stag beetle'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.03


def construir():
    M.besouro_lucanideo('invertebrados_preto_brilho', cor_pronoto='invertebrados_vermelho_pronoto', mand=1.15,
                        elitro=0.85, cor_pernas='preto')


L.principal(__file__, construir)
