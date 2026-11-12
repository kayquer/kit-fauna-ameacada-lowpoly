"""Rívulo (Anablepsoides cearensis) nadando: peixinho alongado bege-amarelado com fileiras de pintas vermelhas nos flancos, dorsal pequena bem recuada e nadadeiras de borda alaranjada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Anablepsoides cearensis'
NOME = 'Rívulo'
NOME_EN = 'Ceara rivulus'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.05


def construir():
    c = M.peixe_pequeno(2.0, 0.22, 0.18, 'bege', ventre='creme_ventre', cauda_tipo='arredondada',
                        cor_nadadeira='laranja', dorsal_t=(.72, .82), anal_t=(.58, .82), dorsal_h=0.7, anal_h=0.8,
                        olho=0.045, iris='prata')
    # nadadeiras claras por dentro da borda laranja
    M.cauda(c, 'arredondada', 0.44, 0.21, 'amarelo_claro', esp=0.035)
    # fileiras de pintas vermelhas
    M.grade_manchas(c, [-0.55 + 0.17 * i for i in range(9)], [-20, 12, 40], (0.018, 0.022, 0.008), 'vermelho')


L.principal(__file__, construir)
