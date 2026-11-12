"""Pirapitinga (Brycon nattereri) nadando: peixe de rio dourado-prateado de dorso mais escuro, mancha umeral escura atrás da cabeça, nadadeiras amareladas, faixa preta no meio da cauda forcada e adiposa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Brycon nattereri'
NOME = 'Pirapitinga'
NOME_EN = 'Pirapitinga'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.4


def construir():
    c = M.peixe_perca(2.0, 0.36, 0.15, 'peixes_osseos_dourado_peixe', ventre='peixes_osseos_prata',
                      dorso='peixes_osseos_oliva_claro', cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.42,
                      cor_nadadeira='amarelo_claro', olho=0.04, iris='prata',
                      dorsal_perfil=[(.46, 0), (.5, .6), (.56, .25), (.6, 0)],
                      anal_perfil=[(.62, 0), (.64, .32), (.9, .12), (.92, 0)])
    M.brycon_detalhes(c)
    # mancha umeral
    pos, rot = c.sup(25, c.y0 + 0.5)
    L.par(L.mancha, pos, (0.05, 0.06, 0.012), 'marrom_escuro', rot=rot)


L.principal(__file__, construir)
