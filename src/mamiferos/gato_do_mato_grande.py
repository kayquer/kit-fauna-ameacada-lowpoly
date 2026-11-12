"""Gato-do-mato-grande em pé: pelagem cinza-amarelada salpicada de pintas pretas pequenas e cheias (sem rosetas), listras na nuca e cauda anelada de preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Leopardus geoffroyi'
NOME = 'Gato-do-mato-grande'
NOME_EN = "Geoffroy's cat"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.9


def construir():
    info = M.felino('mamiferos_gerais_geoffroyi', ventre='branco', comp=0.85, alt=0.38, rx=0.12, rz=0.13,
                    perna_r=0.038, cab_r=0.095, cab_comp=0.2, cor_focinho='branco', orelha=(0.05, 0.045),
                    cor_orelha='preto', cauda_comp=0, pescoco=(0.1, 40))
    M.pintas(info, 26, 'preto', tam=(0.018, 0.02, 0.01), seed=11, f=(0.08, 0.95))
    for x in (0.025, -0.025, 0.0):
        L.mancha((x, -0.34, 0.5), (0.01, 0.05, 0.01), 'preto', rot=(30, 0, 0))
    M.cauda_anelada(M.base_cauda(info), 0.5, 0.035, 'mamiferos_gerais_geoffroyi', 'preto', n=6, ang=60, curva=-6,
                    afina=0.85, ponta='preto')


L.principal(__file__, construir)
