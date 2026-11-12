"""Peixe-papagaio-cinza (Sparisoma axillare) nadando: corpo cinza-esverdeado claro de escamas marcadas, bico claro, mancha escura na axila da peitoral com base amarela e cauda em meia-lua."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Sparisoma axillare'
NOME = 'Peixe-papagaio-cinza'
NOME_EN = 'Grey parrotfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.45


def construir():
    c = M.papagaio(2.0, 0.42, 0.2, 'cinza_claro', ventre='branco', dorso='peixes_osseos_oliva_claro',
                   cor_nadadeira='cinza', bico='bege', iris='vermelho')
    # mancha escura na axila da peitoral e base amarela
    zc, rx, rz = c.em(c.y0 + 0.54)
    L.par(L.mancha, (rx * 0.92, c.y0 + 0.54, zc - rz * 0.2), (0.025, 0.07, 0.06), 'preto', rot=(0, 90, 0))
    L.par(L.mancha, (rx * 0.94, c.y0 + 0.5, zc - rz * 0.05), (0.02, 0.04, 0.05), 'amarelo_ouro', rot=(0, 90, 0))
    # escamas de borda escura
    M.grade_manchas(c, [-0.5 + 0.2 * i for i in range(6)], [-5, 30, 60], (0.04, 0.05, 0.008), 'cinza')


L.principal(__file__, construir)
