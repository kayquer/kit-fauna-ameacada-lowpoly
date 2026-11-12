"""Peixe-batata nadando: peixe alongado de dorso cinza-azulado com pintas amarelas e ventre rosado, crista carnosa amarela na nuca, cabeça rombuda, dorsal longa e cauda truncada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Lopholatilus villarii'
NOME = 'Peixe-batata'
NOME_EN = 'Southern tilefish'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    c = M.peixe_perca(2.0, 0.34, 0.18, 'cinza_azulado', ventre='peixes_osseos_rosado', forma='papagaio',
                      cauda_tipo='emarginada', cor_nadadeira='peixes_osseos_oliva_claro', olho=0.05, iris='prata',
                      dorsal_perfil=[(.3, 0), (.34, .3), (.88, .3), (.9, 0)],
                      anal_perfil=[(.58, 0), (.6, .28), (.88, .25), (.9, 0)])
    # crista carnosa na nuca
    y0 = c.y0
    M.dorsal(c, [(y0 + 0.2, 0), (y0 + 0.24, 0.16), (y0 + 0.36, 0.1), (y0 + 0.4, 0)], 'amarelo_claro', esp=0.04)
    # pintas amarelas no dorso e flancos
    M.manchas(c, 26, (0.022, 0.022, 0.008), 'amarelo_ouro', -0.6, 0.8, ang=(5, 85), seed=10)
    M.boca(c, 0.08, 0.04, 'peixes_osseos_rosa_salmao', dz=-0.15)


L.principal(__file__, construir)
