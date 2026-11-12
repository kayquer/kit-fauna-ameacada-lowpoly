"""Acari-vampiro nadando junto ao fundo: cascudo cinza-esverdeado com grandes pintas pretas espaçadas, focinho comprido com dois dentes longos para baixo e nadadeiras de pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Leporacanthicus joselimai'
NOME = 'Acari-vampiro'
NOME_EN = 'Sultan pleco'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.3


def construir():
    c = M.cascudo(2.0, 0.26, 0.28, 'peixes_osseos_oliva_claro', cor_nadadeira='cinza', boca_cor='grafite',
                  iris='bege')
    # pontas brancas da cauda e da dorsal
    M.cauda(c, 'truncada', 0.54, 0.3, 'branco', esp=0.02)
    M.cauda(c, 'truncada', 0.44, 0.24, 'cinza', esp=0.035)
    # focinho comprido e dois dentes longos (os "caninos" do vampiro)
    zc, rx, rz = c.em(c.y0)
    L.esfera(0.1, (0, c.y0 - 0.02, zc - 0.02), 'peixes_osseos_oliva_claro', escala=(1.4, 1.3, 0.6))
    L.par(L.cano, (0.04, c.y0 + 0.06, zc - rz - 0.02), (0.05, c.y0 + 0.02, zc - rz - 0.12), 0.012, 'branco', lados=3,
          r2=0.003)
    # grandes pintas pretas
    M.manchas(c, 24, (0.045, 0.045, 0.012), 'preto', -0.9, 0.85, ang=(0, 90), seed=13)


L.principal(__file__, construir)
