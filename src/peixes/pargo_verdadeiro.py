"""Pargo-verdadeiro nadando: corpo vermelho-rosado de perfil pontudo, ventre rosa-claro, olho vermelho, peitorais longas e cauda levemente forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Lutjanus purpureus'
NOME = 'Pargo-verdadeiro'
NOME_EN = 'Southern red snapper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.0


def construir():
    c = M.peixe_perca(2.0, 0.42, 0.17, 'peixes_osseos_pargo', ventre='peixes_osseos_pargo_ventre',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.42, olho=0.045, iris='vermelho',
                      dorsal_perfil=[(.3, 0), (.36, .36), (.6, .3), (.68, .32), (.86, .26), (.9, 0)],
                      anal_perfil=[(.66, 0), (.7, .4), (.84, .28), (.87, 0)])
    # peitoral longa pontuda
    M.peitoral(c, c.y0 + 0.55, 0.5, 0.18, 'peixes_osseos_pargo_ventre', forma='longa', abre=20, dz=-0.2)
    M.boca(c, 0.1, 0.03, 'carmim', dz=-0.2)


L.principal(__file__, construir)
