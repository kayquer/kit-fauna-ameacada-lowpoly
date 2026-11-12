"""Jiboinha-grapiúna enrolada: pequena jiboinha cinza-parda com pintas escuras e salpicos alaranjados, mancha clara na nuca e ponta da cauda amarela."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Tropidophis grapiuna'
NOME = 'Jiboinha-grapiúna'
NOME_EN = 'Grapiuna dwarf boa'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    r = 0.045
    pts = M.caminho_enrolado(r, voltas=1.6)
    tr, cab = M.serpente(pts, r, 'repteis_calango_escuro', cabeca='boide')
    M.desenho(tr, 'pintas', 'preto', n=12, f0=0.08, f1=0.9, tam=1.2)
    M.desenho(tr, 'dorso', 'ruivo', n=12, f0=0.1, f1=0.92, tam=0.5)
    M.mancha_em(tr, 0.035, 90, (r * 0.5, r * 0.45, r * 0.18), 'creme')
    M.cauda_ponta(tr, 'amarelo_ouro', frac=0.08)


L.principal(__file__, construir)
