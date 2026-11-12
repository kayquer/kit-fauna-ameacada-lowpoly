"""Tetra-chama nadando: peixinho de corpo alto alaranjado que fica vermelho atrás e embaixo, duas barras pretas verticais atrás da cabeça, nadadeiras vermelhas e adiposa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Hyphessobrycon flammeus'
NOME = 'Tetra-chama'
NOME_EN = 'Flame tetra'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.035


def construir():
    c = M.peixe_perca(2.0, 0.5, 0.18, 'peixes_osseos_tetra', ventre='vermelho', forma='alto',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.45, cor_nadadeira='vermelho',
                      olho=0.07, iris='prata', dorsal_perfil=[(.44, 0), (.47, .75), (.56, .35), (.6, 0)],
                      anal_perfil=[(.58, 0), (.6, .55), (.9, .2), (.92, 0)])
    # duas barras pretas atrás da cabeça
    for y in (-0.5, -0.3):
        M.faixa(c, y, 0.06, 'preto')
    # adiposa
    y0 = c.y0
    M.dorsal(c, [(y0 + 1.58, 0), (y0 + 1.62, 0.1), (y0 + 1.7, 0.08), (y0 + 1.72, 0)], 'peixes_osseos_tetra')


L.principal(__file__, construir)
