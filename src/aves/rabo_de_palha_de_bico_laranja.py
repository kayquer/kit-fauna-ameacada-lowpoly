"""Rabo-de-palha-de-bico-laranja em voo: todo branco com barra diagonal preta na asa, pontas das primárias pretas, faixa preta no olho, bico amarelo-alaranjado e duas penas da cauda muito longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Phaethon lepturus'
NOME = 'Rabo-de-palha-de-bico-laranja'
NOME_EN = 'White-tailed tropicbird'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.9


def construir():
    G = M.ave_voo(comp=0.26, larg=0.05, alt=0.05, env=0.45, corda=0.11, dorso='branco', cab_r=0.04,
                  bico=dict(comp=0.055, r=0.011, ang=8, curva=8, cor='laranja_vivo'), pulso=0.45, pulso_avanco=0.1,
                  recuo=0.45, estreita=0.75, diedro=4,
                  cauda=dict(comp=0.08, larg=0.03, ponta=0.025, forma='cunha', cor='branco'))
    M.flamula(G, 0.38, 'branco')
    M.mancha_cabeca(G, 70, 15, (0.32, 0.95, 0.1), 'preto')               # faixa preta no olho
    M.faixa_asa(G, 0.62, 1.0, 0.0, 0.5, 'preto')                          # primárias externas pretas
    M.faixa_asa(G, 0.12, 0.27, 0.45, 0.75, 'preto')                       # barra diagonal das coberteiras
    M.faixa_asa(G, 0.27, 0.42, 0.3, 0.6, 'preto')
    M.faixa_asa(G, 0.42, 0.52, 0.15, 0.42, 'preto')


L.principal(__file__, construir)
