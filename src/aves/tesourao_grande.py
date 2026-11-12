"""Tesourão-grande macho em voo: todo preto, asas longas e angulosas dobradas no pulso com uma barra parda nas coberteiras, cauda longa em tesoura, bico cinza em gancho e bolsa vermelha na garganta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Fregata minor'
NOME = 'Tesourão-grande'
NOME_EN = 'Great frigatebird'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.2


def construir():
    G = M.ave_voo(comp=0.48, larg=0.07, alt=0.07, env=1.1, corda=0.17, dorso='preto', cab_r=0.058,
                  bico=dict(comp=0.15, r=0.013, ang=4, curva=55, cor='cinza'), pulso=0.36, pulso_avanco=0.45, recuo=1.5,
                  estreita=0.55, diedro=3,
                  cauda=dict(comp=0.48, larg=0.03, ponta=0.11, forma='bifurcada', cor='preto'))
    M.mancha_cabeca(G, 0, -62, (0.6, 1.1, 0.35), 'vermelho', par=False)   # bolsa gular vermelha
    M.faixa_asa(G, 0.08, 0.36, 0.42, 0.62, 'marrom_medio')                # barra parda nas coberteiras


L.principal(__file__, construir)
