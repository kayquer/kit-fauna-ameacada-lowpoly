"""Viola (de focinho curto) pousada no fundo: disco largo e arredondado de focinho curto, cor de areia com faixas transversais pardo-escuras no disco e na cauda grossa, que tem duas dorsais e caudal pequena."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Zapteryx brevirostris'
NOME = 'Viola'
NOME_EN = 'Shortnose guitarfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.65


def construir():
    meio = M.meio_losango(0.9, 0.85, ponta_y=0.03, bojo=0.07, focinho=0.0, pelvica=False)
    d = M.disco(meio, 0.075, 'areia', anel=0.5, centro=(0, 0.0))
    for y, x in ((-0.12, 0.12), (0.05, 0.16), (0.2, 0.12)):
        d.mancha(x, y, (0.09, 0.025), 'pardo_escuro', rot_z=-12, par=True)
    d.pintas(10, 0.01, 'pinta', semente=9)
    d.olhos(0.045, -0.24, 0.013)
    cp = M.cauda_grossa(0.3, 0.8, 0.06, 'areia', dorsais=2, caudal_alt=0.06, d_alt=0.06, larg=0.075,
                        ventre='ventre')
    M.peitorais(cp, 0.45, 0.09, 0.12, 'areia', queda=0, xr=0.9, zr=-0.3, arred=True)
    for y in (0.5, 0.68, 0.86):
        z, rx, rz = cp.em(y)
        L.mancha((0, y, z + rz * 0.95), (rx * 1.1, 0.02, 0.01), M.c('pardo_escuro'))


L.principal(__file__, construir)
