"""Peixe-papagaio-azul-brasileiro nadando: grande, de corpo azul-esverdeado uniforme e testa alta arredondada, bico verde-azulado, peitorais azuis e cauda em meia-lua de pontas longas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Scarus trispinosus'
NOME = 'Peixe-papagaio-azul-brasileiro'
NOME_EN = 'Greenbeak parrotfish'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.9


def construir():
    c = M.papagaio(2.0, 0.46, 0.22, 'peixes_osseos_azul_papagaio', ventre='azul_celeste', dorso='cinza_azulado',
                   cor_nadadeira='azul', bico='verde_agua', iris='amarelo_ouro')
    # testa alta arredondada
    y = c.y0 + 0.15
    zc, rx, rz = c.em(y)
    L.esfera(rz * 0.8, (0, y + 0.05, zc + rz * 0.25), 'peixes_osseos_azul_papagaio', escala=(rx / rz * 1.0, 1.1, 1.0))
    M.cauda(c, 'lunada', 0.6, 0.5, 'azul', esp=0.035)
    M.peitoral(c, c.y0 + 0.55, 0.36, 0.2, 'azul_escuro', dz=-0.05)


L.principal(__file__, construir)
