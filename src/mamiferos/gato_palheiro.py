"""Gato-palheiro em pé: gato atarracado pardo-acinzentado com listras oblíquas ferrugem nos flancos, patas pretas como meias, orelhas pontudas e cauda curta e grossa anelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Leopardus colocolo'
NOME = 'Gato-palheiro'
NOME_EN = 'Pampas cat'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    info = M.felino('mamiferos_gerais_colocolo', ventre='bege', comp=0.72, alt=0.34, rx=0.13, rz=0.14,
                    perna_r=0.04, cab_r=0.1, cab_comp=0.2, orelha=(0.075, 0.05), cor_orelha='grafite',
                    cauda_comp=0, cor_perna='preto', pescoco=(0.1, 40))
    # listras oblíquas ferrugem nos flancos
    for sx, a0 in ((1, 25), (-1, 155)):
        for i in range(5):
            f = 0.2 + i * 0.14
            for da in (0, 30 * sx):
                pos, rot = M.na_pele(info, f, a0 + da, 0.99)
                L.mancha(pos, (0.04, 0.014, 0.01), 'ferrugem', rot=rot)
    M.cauda_anelada(M.base_cauda(info), 0.32, 0.045, 'mamiferos_gerais_colocolo', 'ferrugem', n=5, ang=60,
                    curva=-5, afina=0.85, ponta='preto')


L.principal(__file__, construir)
