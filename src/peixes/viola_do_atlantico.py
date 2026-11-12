"""Viola-do-atlântico pousada no fundo: corpo de violão com a frente achatada em triângulo de focinho pontudo e a traseira de tubarão, cinza-areia salpicado de pintinhas brancas, com duas dorsais e cauda sem lobo inferior."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Pseudobatos lentiginosus'
NOME = 'Viola-do-atlântico'
NOME_EN = 'Atlantic guitarfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.75


def construir():
    meio = M.meio_losango(0.9, 0.6, ponta_y=0.02, bojo=-0.02, focinho=0.15, pelvica=False)
    d = M.disco(meio, 0.07, 'areia', anel=0.5, centro=(0, 0.0))
    d.pintas(24, 0.01, 'pinta', t=(0.2, 0.85), semente=6)
    d.olhos(0.045, -0.3, 0.013)
    cp = M.cauda_grossa(0.25, 1.0, 0.065, 'areia', dorsais=2, caudal_alt=0.08, d_alt=0.08, larg=0.08,
                        ventre='ventre')
    M.peitorais(cp, 0.45, 0.1, 0.13, 'areia', queda=0, xr=0.9, zr=-0.3, arred=True)
    M.pintas(cp, 10, 0.3, 0.9, 0.01, 'pinta', angs=(30, 150), semente=3)


L.principal(__file__, construir)
