"""Peixe-papagaio-cinza (Sparisoma frondosum) nadando: macho verde-esmeralda de dorso mais escuro e ventre turquesa, bico verde-claro, olho vermelho, nadadeiras com borda rosada e cauda em meia-lua."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Sparisoma frondosum'
NOME = 'Peixe-papagaio-cinza'
NOME_EN = "Agassiz's parrotfish"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    c = M.papagaio(2.0, 0.42, 0.2, 'peixes_osseos_verde_papagaio', ventre='turquesa', dorso='verde_escuro',
                   cor_nadadeira='turquesa', bico='verde_limao', iris='vermelho')
    # borda rosada da dorsal, anal e cauda
    y0 = c.y0
    M.dorsal(c, [(y0 + 0.6, 0), (y0 + 0.62, 0.15), (y0 + 1.7, 0.15), (y0 + 1.75, 0)], 'coral', esp=0.03, emb=-0.02)
    M.anal(c, [(y0 + 1.34, 0), (y0 + 1.36, 0.14), (y0 + 1.7, 0.14), (y0 + 1.75, 0)], 'coral', esp=0.03, emb=-0.02)
    M.cauda(c, 'lunada', 0.4, 0.3, 'verde_escuro', esp=0.035)
    # escamas de borda clara
    M.grade_manchas(c, [-0.5 + 0.2 * i for i in range(6)], [0, 35], (0.04, 0.05, 0.008), 'verde_agua')


L.principal(__file__, construir)
