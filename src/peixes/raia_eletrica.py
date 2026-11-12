"""Raia-elétrica pousada no fundo: disco redondo e grosso bege-acinzentado com manchas pardas grandes, cauda curta e carnuda com duas dorsais e nadadeira caudal grande."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Tetronarce puelcha'
NOME = 'Raia-elétrica'
NOME_EN = 'Argentine torpedo'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.0


def construir():
    meio = M.meio_redondo(0.42, larg=1.0, n=8, pelvica=True)
    d = M.disco(meio, 0.13, 'pedra', anel=0.55)
    d.pintas(9, 0.045, 'pardo_escuro', t=(0.2, 0.8), semente=3)
    d.olhos(0.05, -0.2, 0.012)
    M.cauda_grossa(0.36, 0.55, 0.07, 'pedra', dorsais=2, caudal_alt=0.13, d_alt=0.09, larg=0.08)


L.principal(__file__, construir)
