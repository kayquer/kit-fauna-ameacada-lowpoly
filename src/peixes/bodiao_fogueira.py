"""Bodião-fogueira nadando: bodião alongado rosa-alaranjado com listras longitudinais amarelas e verdes, focinho pontudo, dorsal longa e cauda truncada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Halichoeres rubrovirens'
NOME = 'Bodião-fogueira'
NOME_EN = 'Trindade wrasse'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    c = M.peixe_perca(2.0, 0.3, 0.14, 'peixes_osseos_rosa_salmao', ventre='rosa', cauda_tipo='truncada',
                      cor_nadadeira='amarelo_claro', olho=0.035, iris='vermelho',
                      dorsal_perfil=[(.26, 0), (.3, .32), (.86, .32), (.9, 0)],
                      anal_perfil=[(.56, 0), (.6, .3), (.86, .3), (.89, 0)])
    # listras longitudinais amarelas e verdes
    M.listra(c, 55, -0.85, 0.95, 0.025, 'amarelo', n=7)
    M.listra(c, 22, -0.8, 0.95, 0.025, 'verde_limao', n=7)
    M.listra(c, -12, -0.7, 0.9, 0.02, 'amarelo', n=6)
    M.boca(c, 0.05, 0.025, 'coral', dz=-0.1)


L.principal(__file__, construir)
