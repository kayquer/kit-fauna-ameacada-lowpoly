"""Neon nadando: gobião pequeno e alongado preto-azulado com uma listra amarela viva do focinho à cauda, ventre acinzentado e duas dorsais."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Elacatinus figaro'
NOME = 'Neon'
NOME_EN = 'Brazilian neon goby'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.04


def construir():
    c = M.peixe_pequeno(2.0, 0.22, 0.2, 'preto', ventre='grafite', cauda_tipo='arredondada', cor_nadadeira='grafite',
                        dorsal_t=(.6, .82), anal_t=(.6, .82), dorsal_h=1.0, anal_h=0.9, olho=0.04, iris='cinza')
    y0 = c.y0
    # primeira dorsal (góbios têm duas)
    M.dorsal(c, [(y0 + 0.62, 0), (y0 + 0.66, 0.2), (y0 + 0.86, 0.15), (y0 + 0.9, 0)], 'grafite')
    # listra amarela do focinho até a cauda (passando acima do olho)
    M.listra(c, 52, -0.95, 0.85, 0.035, 'amarelo_ouro', n=8, esp=0.012, fora=1.0)
    L.mancha((0, c.y0 + 0.02, c.em(c.y0)[0] + 0.06), (0.04, 0.06, 0.02), 'amarelo_ouro')


L.principal(__file__, construir)
