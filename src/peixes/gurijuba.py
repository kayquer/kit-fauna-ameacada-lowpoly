"""Gurijuba nadando: bagre marinho grande cinza-azulado de ventre claro, cabeça larga com escudo ósseo escuro na nuca, espinho forte na dorsal, adiposa grande, barbilhões curtos e cauda forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Sciades parkeri'
NOME = 'Gurijuba'
NOME_EN = 'Gillbacker sea catfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.9


def construir():
    c = M.bagre(2.0, 0.28, 0.3, 'cinza_azulado', ventre='cinza_claro', cor_nadadeira='grafite', barb_comp=0.22,
                olho=0.028, dorsal_alt=0.9, barb_cor='cinza_claro')
    y0 = c.y0
    # escudo ósseo da cabeça
    pos, rot = c.sup(90, y0 + 0.28, 0.98)
    L.mancha(pos, (0.16, 0.28, 0.035), 'grafite', rot=rot)
    # adiposa grande
    M.dorsal(c, [(y0 + 1.36, 0), (y0 + 1.42, 0.12), (y0 + 1.72, 0.1), (y0 + 1.76, 0)], 'grafite')


L.principal(__file__, construir)
