"""Piabanha nadando: peixe de rio alongado prateado de dorso verde-oliva, escamas marcadas, nadadeiras amarelo-acinzentadas, faixa preta no meio da cauda forcada e adiposa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Brycon insignis'
NOME = 'Piabanha'
NOME_EN = 'Piabanha'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.5


def construir():
    c = M.peixe_perca(2.0, 0.3, 0.14, 'peixes_osseos_prata', ventre='branco', dorso='verde_oliva',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.4, cor_nadadeira='peixes_osseos_oliva_claro',
                      olho=0.04, iris='prata',
                      dorsal_perfil=[(.46, 0), (.5, .65), (.56, .25), (.6, 0)],
                      anal_perfil=[(.62, 0), (.64, .32), (.9, .12), (.92, 0)])
    M.brycon_detalhes(c)
    M.grade_manchas(c, [-0.5 + 0.2 * i for i in range(6)], [-5, 25], (0.04, 0.05, 0.008), 'prata_azulada')


L.principal(__file__, construir)
