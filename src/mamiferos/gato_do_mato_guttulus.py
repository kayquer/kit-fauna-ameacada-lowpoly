"""Gato-do-mato (Leopardus guttulus) em pé: gato pequeno de pelagem ocre escura coberta de rosetas pretas pequenas e densas, orelhas com dorso preto e cauda anelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Leopardus guttulus'
NOME = 'Gato-do-mato'
NOME_EN = 'Southern tiger cat'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.8


def construir():
    info = M.felino('caramelo', comp=0.8, alt=0.36, rx=0.11, rz=0.12, perna_r=0.035, cab_r=0.088, cab_comp=0.19,
                    orelha=(0.055, 0.042), cor_orelha='preto', cauda_comp=0, pescoco=(0.1, 40))
    M.rosetas(info, 15, 'preto', 'marrom_medio', tam=0.026, seed=21, f=(0.06, 0.95))
    for x in (0.02, -0.02):
        L.mancha((x, -0.32, 0.47), (0.01, 0.05, 0.01), 'preto', rot=(30, 0, 0))
    M.cauda_anelada(M.base_cauda(info), 0.5, 0.03, 'caramelo', 'preto', n=7, ang=55, curva=-6, afina=0.8,
                    ponta='preto')


L.principal(__file__, construir)
