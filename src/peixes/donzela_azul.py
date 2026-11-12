"""Donzela-azul nadando: corpo alto e curto marrom-escuro com pintas azul-claras brilhantes no dorso, olho de íris esverdeada e cauda amarela vistosa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Microspathodon chrysurus'
NOME = 'Donzela-azul'
NOME_EN = 'Yellowtail damselfish'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.21


def construir():
    c = M.peixe_perca(2.0, 0.62, 0.2, 'marrom_escuro', ventre='peixes_osseos_cascudo', forma='alto',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.55, cor_nadadeira='marrom_escuro',
                      olho=0.05, iris='verde_oliva',
                      dorsal_perfil=[(.2, 0), (.26, .32), (.6, .38), (.82, .6), (.92, .35), (.94, 0)],
                      anal_perfil=[(.62, 0), (.68, .55), (.86, .5), (.9, 0)])
    # cauda amarela por cima da caudal escura
    M.cauda(c, 'forcada', 0.5, 0.55, 'amarelo_ouro', esp=0.04)
    # pintas azul-claras no dorso e flancos de cima
    M.manchas(c, 26, (0.03, 0.03, 0.01), 'peixes_osseos_neon_azul', -0.6, 0.6, ang=(10, 85), seed=2)


L.principal(__file__, construir)
