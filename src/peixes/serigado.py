"""Serigado nadando: garoupa alongada cinza-bege coberta de pintinhas marrons, canto da boca e bordas das nadadeiras amarelos e cauda de pontas salientes."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Mycteroperca interstitialis'
NOME = 'Serigado'
NOME_EN = 'Yellowmouth grouper'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.85


def construir():
    c = M.peixe_perca(2.0, 0.36, 0.19, 'pedra', ventre='cinza_claro', cauda_tipo='emarginada',
                      cor_nadadeira='pardo', olho=0.035, iris='amarelo_ouro', boca_cor='amarelo_ouro',
                      dorsal_perfil=[(.27, 0), (.32, .38), (.56, .3), (.64, .45), (.86, .42), (.9, 0)])
    # canto da boca amarelo
    zc, rx, rz = c.em(c.y0 + 0.12)
    L.par(L.mancha, (rx * 0.95, c.y0 + 0.12, zc - rz * 0.35), (0.02, 0.09, 0.03), 'amarelo_ouro', rot=(0, 90, 0))
    # bordas amarelas da peitoral e da cauda
    M.peitoral(c, c.y0 + 0.56, 0.3, 0.15, 'amarelo_claro', dz=-0.28, recuo=0.86)
    # pintinhas marrons por todo o corpo
    M.manchas(c, 40, (0.022, 0.022, 0.008), 'marrom_medio', -0.75, 0.8, ang=(-55, 88), seed=12)


L.principal(__file__, construir)
