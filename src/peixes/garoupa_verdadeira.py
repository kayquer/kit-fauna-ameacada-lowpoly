"""Garoupa-verdadeira nadando: corpo robusto pardo-avermelhado com manchas claras irregulares, ventre amarelo-alaranjado, boca grande e cauda truncada de borda clara."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Epinephelus marginatus'
NOME = 'Garoupa-verdadeira'
NOME_EN = 'Dusky grouper'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.5


def construir():
    c = M.peixe_perca(2.0, 0.42, 0.22, 'peixes_osseos_garoupa', ventre='peixes_osseos_garoupa_ventre',
                      cauda_tipo='truncada', olho=0.035, boca_cor='marrom_escuro', cauda_borda='bege',
                      dorsal_perfil=[(.25, 0), (.3, .42), (.52, .32), (.62, .5), (.84, .45), (.9, 0)])
    # manchas claras irregulares no dorso e flancos
    M.manchas(c, 22, lambda r: (r.uniform(0.04, 0.07), r.uniform(0.05, 0.09), 0.012), 'bege', -0.75, 0.75,
              ang=(-10, 80), seed=4)


L.principal(__file__, construir)
