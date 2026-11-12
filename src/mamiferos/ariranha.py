"""Ariranha em pé com a cabeça erguida: lontra gigante marrom-escura de corpo longo, cabeça larga e achatada, mancha creme irregular na garganta, patas curtas com membranas e cauda achatada como remo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Pteronura brasiliensis'
NOME = 'Ariranha'
NOME_EN = 'Giant otter'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.7


def construir():
    cor = 'mamiferos_gerais_ariranha'
    perfil = ((0.0, 0.6, 0.6, 0.02), (0.15, 0.9, 0.9, 0.0), (0.55, 1.0, 1.0, 0.0), (0.85, 0.95, 0.9, -0.01),
              (1.0, 0.6, 0.55, -0.03))
    info = M.quadrupede(cor, 0.85, 0.2, 0.12, 0.12, 0.045, perfil=perfil, cor_ventre='marrom_medio',
                        pe=(0.09, 0.1, 0.025), cor_pe='marrom_escuro', perna_lados=5, afast=0.7, fd=0.16, ft=0.82,
                        hock=0.2,
                        pescoco=dict(comp=0.2, ang=40, r=0.08, r_base=0.11, f=0.05, dz=0.2),
                        cab=dict(comp=0.2, r=0.085, ang=5, focinho=0.35, r_focinho=0.05, nariz='preto',
                                 r_olho=0.012, larg=1.25, alto=0.75, olho_pos=0.6),
                        orelha=dict(alt=0.035, larg=0.022, tipo='redonda', inclina=30, dx=0.62, dy=0.2, dz=0.55))
    # mancha creme na garganta (cada ariranha tem a sua)
    n = info['cab']['nuca']
    L.mancha((0, n.y + 0.03, n.z - 0.065), (0.05, 0.05, 0.035), 'creme', rot=(40, 0, 0))
    L.mancha((0.03, n.y + 0.07, n.z - 0.1), (0.03, 0.03, 0.025), 'creme', rot=(40, 0, 0))
    # cauda achatada em remo
    L.tubo([(0, 0.4, 0.18), (0, 0.55, 0.12), (0, 0.72, 0.06), (0, 0.85, 0.03)],
           [(0.075, 0.06), (0.07, 0.035), (0.05, 0.022), (0.0, 0.0)], cor, lados=6)


L.principal(__file__, construir)
