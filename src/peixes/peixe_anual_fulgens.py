"""Peixe-anual (Cynopoecilus fulgens) nadando: peixinho alongado pardo-avermelhado com uma faixa escura no flanco ladeada por pintas claras, dorsal e anal recuadas de borda vermelha e cauda arredondada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Cynopoecilus fulgens'
NOME = 'Peixe-anual'
NOME_EN = 'Annual killifish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.05


def construir():
    c = M.peixe_pequeno(2.0, 0.22, 0.16, 'ruivo', ventre='bege', cauda_tipo='arredondada',
                        cor_nadadeira='vermelho_escuro', dorsal_t=(.6, .84), anal_t=(.54, .84), dorsal_h=1.0,
                        anal_h=1.1, olho=0.04, iris='amarelo_claro')
    # faixa escura lateral
    M.listra(c, 5, -0.8, 0.95, 0.04, 'marrom_escuro', n=7)
    # pintas claras acima da faixa
    M.grade_manchas(c, [-0.6 + 0.2 * i for i in range(8)], [38], (0.018, 0.02, 0.008), 'creme_ventre')


L.principal(__file__, construir)
