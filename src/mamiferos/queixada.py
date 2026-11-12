"""Queixada em pé: porco-do-mato preto-grisalho de corpo alto e estreito, cabeça em cunha com disco do focinho, queixo e mandíbula brancos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Tayassu pecari'
NOME = 'Queixada'
NOME_EN = 'White-lipped peccary'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    perfil = ((0.0, 0.6, 0.7, 0.0), (0.18, 0.95, 1.0, 0.02), (0.5, 1.0, 1.0, 0.0), (0.85, 0.92, 0.9, -0.02),
              (1.0, 0.5, 0.55, -0.03))
    info = M.quadrupede('mamiferos_gerais_queixada', 0.8, 0.36, 0.14, 0.19, 0.03, perfil=perfil,
                        cor_ventre='grafite', pe=(0.045, 0.06, 0.04), cor_pe='preto', perna_lados=4, afast=0.55,
                        fd=0.17, ft=0.83,
                        cab=dict(comp=0.36, r=0.13, ang=22, focinho=0.55, r_focinho=0.05, nariz='grafite',
                                 r_olho=0.016, larg=0.78, alto=1.0, olho_pos=0.3),
                        orelha=dict(alt=0.06, larg=0.035, tipo='pontuda', inclina=25, dx=0.5, dy=-0.1, dz=0.7))
    ch = info['cab']
    # disco do focinho
    pt, d = ch['ponta'], ch['d']
    L.cano(tuple(pt - d * 0.01), tuple(pt + d * 0.025), 0.048, 'grafite', lados=6)
    # queixo e mandíbula brancos (a marca que dá o nome)
    pm = ch['base_focinho']
    L.mancha((0, pm.y + 0.02, pm.z - 0.055), (0.07, 0.11, 0.035), 'branco', rot=(-20, 0, 0))
    L.par(L.mancha, (0.058, pm.y + 0.06, pm.z - 0.02), (0.022, 0.09, 0.05), 'branco', rot=(-20, 0, 0))


L.principal(__file__, construir)
