"""Rívulo (Kryptolebias brasiliensis) nadando: peixinho alongado pardo-avermelhado de cabeça achatada, fileiras de pintas vermelhas nos flancos, ocelo escuro no alto da base da cauda e cauda arredondada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Kryptolebias brasiliensis'
NOME = 'Rívulo'
NOME_EN = 'Brazilian rivulus'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.07


def construir():
    c = M.peixe_pequeno(2.0, 0.24, 0.2, 'castanho', ventre='bege', cauda_tipo='arredondada', cor_nadadeira='pardo',
                        dorsal_t=(.66, .84), anal_t=(.56, .84), dorsal_h=0.7, anal_h=0.8, olho=0.045,
                        iris='amarelo_claro')
    # fileiras de pintas vermelhas
    M.grade_manchas(c, [-0.6 + 0.2 * i for i in range(8)], [-10, 25], (0.02, 0.022, 0.008), 'vermelho')
    # ocelo escuro de borda clara no alto da base da cauda
    zc, rx, rz = c.em(c.y1)
    L.par(L.mancha, (0.02, c.y1 + 0.08, zc + rz * 0.9), (0.012, 0.06, 0.06), 'bege')
    L.par(L.mancha, (0.026, c.y1 + 0.08, zc + rz * 0.9), (0.012, 0.04, 0.04), 'preto')


L.principal(__file__, construir)
