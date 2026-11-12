"""Calango (Eurolophosaurus amathites) erguido na areia das dunas: calanguinho bege-areia com crista baixa no dorso, lados da cabeça e do pescoço manchados de preto e branco e papo preto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Eurolophosaurus amathites'
NOME = 'Calango'
NOME_EN = 'Amathites lava lizard'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def construir():
    c = M.lagarto('repteis_areia', cor_cabeca='repteis_areia', cor_cauda='repteis_areia', erguido=0.08, larg=0.12, alt=0.085,
                  cauda=1.3, curva=-0.3)
    for ang in (15, 165, 40, 140):
        M.mancha_em(c['tronco'], 0.06, ang, (0.02, 0.035, 0.012), 'preto')
    for ang in (25, 155):
        M.mancha_em(c['tronco'], 0.13, ang, (0.016, 0.03, 0.01), 'branco')
    for ang in (20, 160):
        M.mancha_em(c['cabeca'], 0.75, ang, (0.02, 0.04, 0.01), 'preto')
    M.garganta(c, 'preto')
    M.espinhos(c['tronco'], 0.05, 0.95, 7, 0.022, 'repteis_areia_escura')
    M.pintas(c['tronco'], 5, 'repteis_areia_escura', 0.014, angs=(55, 125), f0=0.25)


L.principal(__file__, construir)
