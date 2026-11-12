"""Blênio (Malacoctenus brunoi) apoiado no fundo: peixinho alongado esbranquiçado com barras e manchas marrom-escuras irregulares, pintas vermelhas, dorsal comprida da nuca à cauda e peitorais em leque."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Malacoctenus brunoi'
NOME = 'Blênio'
NOME_EN = "Bruno's blenny"
CATEGORIA = 'VU'
TAMANHO_REAL = 0.06


def construir():
    c = M.peixe_pequeno(2.0, 0.24, 0.17, 'creme_ventre', cauda_tipo='truncada', cor_nadadeira='bege',
                        dorsal_t=(.18, .86), anal_t=(.5, .86), dorsal_h=0.75, anal_h=0.6, olho=0.045, iris='vermelho')
    # peitorais grandes em leque
    M.peitoral(c, c.y0 + 0.36, 0.3, 0.3, 'bege', forma='leque', abre=40, dz=-0.4)
    # barras e manchas marrom-escuras
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        M.barra(c, y, 0.13, 'marrom_escuro', ang=(-30, 90), n=3)
    # pintas vermelhas
    M.manchas(c, 12, (0.02, 0.02, 0.008), 'vermelho', -0.7, 0.7, ang=(-40, 30), seed=5)
    # cirros sobre o olho
    pos = c.ponto(60, c.y0 + 0.2)
    L.par(L.cano, pos, (pos[0], pos[1], pos[2] + 0.1), 0.01, 'marrom_escuro', lados=3, r2=0.003)


L.principal(__file__, construir)
