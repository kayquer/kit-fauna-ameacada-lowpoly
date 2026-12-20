"""Donzelinha pousada de asas fechadas sobre o dorso: tórax preto com listras azul-claras, olhos escuros separados e abdome fino escuro com anéis claros e ponta branca."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Epipotoneura nehalennia'
NOME = 'Libélula'
NOME_EN = 'Nehalennia threadtail'
CATEGORIA = 'DD'
TAMANHO_REAL = 0.035


def construir():
    M.libelula('preto', 'grafite', 'marrom_escuro', comp=1.7, asas='fechadas', olhos_juntos=False, grosso=0.8,
               aneis=[(t, 'cinza_claro') for t in (0.15, 0.32, 0.49, 0.66)], cor_ponta='branco')
    L.par(L.mancha, (0.045, -0.32, 0.16), (0.01, 0.07, 0.03), 'azul_celeste', rot=(0, 0, 20))


L.principal(__file__, construir)
