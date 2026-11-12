"""Cação-viola pousado no fundo: viola grande pardo liso, sem pintas, com a frente achatada em triângulo de focinho longo e pontudo, traseira de tubarão com duas dorsais altas e cauda sem lobo inferior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Pseudobatos horkelii'
NOME = 'Cação-viola'
NOME_EN = 'Brazilian guitarfish'
CATEGORIA = 'CR'
TAMANHO_REAL = 1.4


def construir():
    meio = M.meio_losango(0.95, 0.6, ponta_y=0.04, bojo=-0.03, focinho=0.22, pelvica=False)
    d = M.disco(meio, 0.075, 'pardo', anel=0.5, centro=(0, 0.0))
    d.olhos(0.045, -0.3, 0.013)
    # ponta do focinho mais clara, translúcida
    L.mancha(d.em(0, -0.58, 0.004), (0.035, 0.1, 0.008), M.c('bege'))
    cp = M.cauda_grossa(0.27, 1.05, 0.07, 'pardo', dorsais=2, caudal_alt=0.09, d_alt=0.1, larg=0.085,
                        ventre='ventre')
    M.peitorais(cp, 0.48, 0.11, 0.14, 'pardo', queda=0, xr=0.9, zr=-0.3, arred=True)


L.principal(__file__, construir)
