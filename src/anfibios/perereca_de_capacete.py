"""Perereca-de-capacete sentada: perereca parda e robusta de cabeça grande, achatada e coberta por um capacete ósseo de bordas salientes, focinho em bico de pato, dorso com manchas castanho-escuras, pernas barradas e discos largos nos dedos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import anfibios as M  # noqa: E402

ESPECIE = 'Aparasphenodon pomba'
NOME = 'Perereca-de-capacete'
NOME_EN = 'Pomba casque-headed frog'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.055


def construir():
    A = M.sapo('anfibios_bege_perereca', 'anfibios_creme_amarelado', larg=1.0, alt=0.85, cab=1.2, focinho=0.1,
               pernas=1.1, bracos=1.05, postura=0.35, olho=0.95, discos='anfibios_pardo_claro', r_disco=0.028)
    # capacete ósseo: placa achatada e larga no alto da cabeça, com bordas que passam dos lados do crânio
    cz, rx, rz = M.perfil(A, -0.3)
    y0, y1 = -0.58, -0.16
    zt = cz + rz * 0.9
    L.tubo([(0, y0, zt - 0.03), (0, -0.48, zt - 0.005), (0, -0.3, zt + 0.005), (0, y1, zt - 0.01)],
           [(0.06, 0.015), (0.17, 0.022), (0.24, 0.026), (0.2, 0.02)], 'anfibios_castanho_claro', lados=6)
    # olhos acima do capacete
    pe, r = A['olho'], A['r_olho']
    L.par(L.esfera, r * 0.95, (pe[0], pe[1], pe[2] + r * 0.25), 'anfibios_iris')
    L.par(L.mancha, (pe[0] + r * 0.82, pe[1] - r * 0.3, pe[2] + r * 0.3), (r * 0.16, r * 0.5, r * 0.32), 'olho',
          rot=(0, 0, -25))
    M.pintas(A, 9, 'anfibios_castanho', semente=4, tam=(0.045, 0.05), y=(-0.12, 0.34), ang=(25, 155))
    M.manchas_membros(A, 'anfibios_castanho', n_coxa=2)


L.principal(__file__, construir)
