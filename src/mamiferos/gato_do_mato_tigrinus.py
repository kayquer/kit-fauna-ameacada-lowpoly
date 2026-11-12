"""Gato-do-mato (Leopardus tigrinus) em pé: o menor gato do Brasil, esguio, amarelo-claro com rosetas pequenas abertas em fileiras, ventre branco e cauda fina anelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Leopardus tigrinus'
NOME = 'Gato-do-mato'
NOME_EN = 'Northern tiger cat'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.8


def construir():
    info = M.felino('fulvo', ventre='branco', comp=0.82, alt=0.37, rx=0.1, rz=0.11, perna_r=0.032, cab_r=0.082,
                    cab_comp=0.19, cor_focinho='branco', orelha=(0.06, 0.042), cor_orelha='grafite', cauda_comp=0,
                    pescoco=(0.1, 40))
    # rosetas em fileiras longitudinais
    for ang in (35, 60, 120, 145):
        for i in range(4):
            f = 0.16 + i * 0.2 + (0.05 if ang in (60, 120) else 0)
            pos, rot = M.na_pele(info, f, ang, 0.97)
            L.mancha(pos, (0.022, 0.03, 0.012), 'preto', rot=rot)
            pos, rot = M.na_pele(info, f, ang, 1.0)
            L.mancha(pos, (0.012, 0.016, 0.008), 'caramelo', rot=rot)
    M.cauda_anelada(M.base_cauda(info), 0.42, 0.026, 'fulvo', 'preto', n=6, ang=55, curva=-6, afina=0.8,
                    ponta='preto')


L.principal(__file__, construir)
