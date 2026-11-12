"""Gato-maracajá em pé: gato pequeno fulvo com rosetas grandes abertas, olhos enormes, cabeça curta e cauda muito longa e anelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Leopardus wiedii'
NOME = 'Gato-maracajá'
NOME_EN = 'Margay'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    info = M.felino('fulvo', comp=0.85, alt=0.4, rx=0.12, rz=0.13, perna_r=0.04, cab_r=0.1, cab_comp=0.2,
                    orelha=(0.055, 0.045), cauda_comp=0, pescoco=(0.1, 40), r_olho=0.026)
    M.rosetas(info, 12, 'preto', 'caramelo', tam=0.04, seed=4)
    # listras do dorso e da nuca
    for x in (0.02, -0.02):
        L.mancha((x, -0.32, 0.53), (0.012, 0.06, 0.01), 'preto', rot=(30, 0, 0))
    M.cauda_anelada(M.base_cauda(info), 0.85, 0.035, 'fulvo', 'preto', n=7, ang=55, curva=-12, afina=0.8,
                    ponta='preto')


L.principal(__file__, construir)
