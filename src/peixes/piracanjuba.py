"""Piracanjuba nadando: peixe de rio prateado de escamas marcadas, dorso cinza, nadadeiras e cauda forcada vermelho-alaranjadas com faixa preta no meio da cauda e nadadeira adiposa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Brycon orbignyanus'
NOME = 'Piracanjuba'
NOME_EN = 'Piracanjuba'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.8


def construir():
    c = M.peixe_perca(2.0, 0.42, 0.16, 'peixes_osseos_prata', ventre='branco', dorso='cinza',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.45, cor_nadadeira='laranja_vivo',
                      olho=0.045, iris='prata_azulada',
                      dorsal_perfil=[(.46, 0), (.5, .55), (.56, .25), (.6, 0)],
                      anal_perfil=[(.62, 0), (.64, .32), (.9, .12), (.92, 0)])
    M.brycon_detalhes(c)
    # escamas marcadas
    M.grade_manchas(c, [-0.5 + 0.2 * i for i in range(6)], [-5, 30], (0.045, 0.05, 0.008), 'prata_azulada')


L.principal(__file__, construir)
