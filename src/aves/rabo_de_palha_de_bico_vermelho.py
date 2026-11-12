"""Rabo-de-palha-de-bico-vermelho em voo: branco com o dorso e as coberteiras finamente barrados de preto, primárias externas pretas, faixa preta do olho à nuca, bico vermelho e duas penas da cauda muito longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Phaethon aethereus'
NOME = 'Rabo-de-palha-de-bico-vermelho'
NOME_EN = 'Red-billed tropicbird'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.05


def construir():
    G = M.ave_voo(comp=0.3, larg=0.058, alt=0.056, env=0.52, corda=0.13, dorso='branco', cab_r=0.045,
                  bico=dict(comp=0.065, r=0.013, ang=8, curva=8, cor='vermelho'), pulso=0.45, pulso_avanco=0.1,
                  recuo=0.45, estreita=0.75, diedro=4,
                  cauda=dict(comp=0.09, larg=0.035, ponta=0.03, forma='cunha', cor='branco'))
    M.flamula(G, 0.42, 'branco')
    M.mancha_cabeca(G, 80, 15, (0.32, 1.3, 0.1), 'preto')                # faixa do olho até a nuca
    M.mancha_cabeca(G, 180, 12, (0.7, 0.3, 0.1), 'preto', par=False)
    M.faixa_asa(G, 0.6, 1.0, 0.0, 0.45, 'preto')                          # primárias externas
    for v in (0.22, 0.45, 0.68):
        M.faixa_asa(G, 0.05, 0.42, v, v + 0.07, 'preto')                  # barrado fino das coberteiras
    for s in (0.25, 0.12, 0.0, -0.12, -0.24):
        M.mancha_corpo(G, 90, s, (0.75, 0.07, 0.1), 'preto', par=False, k=1.0)   # barrado do dorso


L.principal(__file__, construir)
