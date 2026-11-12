"""Bodião-de-trindade nadando: peixe-papagaio pequeno verde-água de ventre amarelado, escamas de borda escura, bico claro, olho vermelho e cauda truncada com pontas escuras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Sparisoma rocha'
NOME = 'Bodião-de-trindade'
NOME_EN = 'Trindade parrotfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.2


def construir():
    c = M.papagaio(2.0, 0.4, 0.19, 'verde_agua', ventre='amarelo_claro', dorso='turquesa', cor_nadadeira='turquesa',
                   bico='bege', iris='vermelho', cauda_tipo='truncada')
    # pontas escuras da cauda
    zc, rx, rz = c.em(c.y1)
    for s in (1, -1):
        L.lamina([(c.y1 + 0.38, zc + s * 0.24), (c.y1 + 0.5, zc + s * 0.3), (c.y1 + 0.5, zc + s * 0.38),
                  (c.y1 + 0.4, zc + s * 0.38)], 0.035, 'azul_escuro')
    # escamas de borda escura
    M.grade_manchas(c, [-0.5 + 0.2 * i for i in range(6)], [-5, 30, 62], (0.035, 0.045, 0.008), 'verde_musgo')


L.principal(__file__, construir)
