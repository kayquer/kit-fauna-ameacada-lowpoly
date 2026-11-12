"""Peixe-papagaio-banana nadando: corpo azul-arroxeado com faixas rosa-alaranjadas no dorso, duas barras claras nos flancos, bico turquesa e cauda verde-amarelada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Scarus zelindae'
NOME = 'Peixe-papagaio-banana'
NOME_EN = "Zelinda's parrotfish"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    c = M.papagaio(2.0, 0.42, 0.2, 'lilas', ventre='azul_celeste', dorso='roxo', cor_nadadeira='azul',
                   bico='turquesa', iris='amarelo_ouro', cauda_tipo='emarginada', cauda_cor='verde_limao')
    # faixas rosa-alaranjadas no dorso
    M.listra(c, 62, -0.7, 0.7, 0.03, 'coral', n=6)
    M.listra(c, 40, -0.4, 0.5, 0.025, 'coral', n=5)
    # barras claras nos flancos
    for y in (-0.05, 0.3):
        M.barra(c, y, 0.12, 'branco', ang=(-25, 50), n=3)


L.principal(__file__, construir)
