"""Anta em pé: corpo pesado cinza-amarronzado escuro em forma de barril, tromba curta e móvel, crina baixa na nuca, orelhas redondas de borda branca e patas curtas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Tapirus terrestris'
NOME = 'Anta'
NOME_EN = 'Lowland tapir'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.2


def construir():
    perfil = ((0.0, 0.6, 0.65, 0.0), (0.15, 0.92, 0.95, 0.0), (0.5, 1.0, 1.0, 0.0), (0.8, 1.0, 1.05, 0.03),
              (1.0, 0.6, 0.7, 0.02))
    info = M.quadrupede('mamiferos_gerais_anta', 1.2, 0.55, 0.21, 0.25, 0.065, perfil=perfil,
                        cor_ventre='grafite', pe=(0.12, 0.13, 0.05), cor_pe='preto', perna_lados=5, afast=0.6,
                        pescoco=dict(comp=0.2, ang=12, r=0.13, r_base=0.17, f=0.07, dz=0.2),
                        cab=dict(comp=0.38, r=0.12, ang=32, focinho=0.38, r_focinho=0.065, nariz='preto',
                                 r_olho=0.018, larg=0.78, alto=1.3, olho_pos=0.4),
                        orelha=dict(alt=0.09, larg=0.05, tipo='redonda', cor='branco',
                                    cor_dentro='mamiferos_gerais_anta', inclina=15, dx=0.45, dy=0.6, dz=0.75),
                        cau=dict(comp=0.08, r=0.035, ang=70, curva=0, n=1, afina=0.5, dz=0.5))
    ch = info['cab']
    # ponta da tromba curvada para baixo
    pt = ch['ponta']
    L.cano(tuple(pt), (0, pt.y - 0.03, pt.z - 0.07), 0.042, 'mamiferos_gerais_anta', lados=5, r2=0.03)
    # crina curta e escura da nuca à cernelha
    nuca = ch['nuca']
    L.lamina([(-0.02, 0.0), (0.0, 0.05), (0.26, 0.04), (0.3, 0.0)], 0.03, 'preto',
             pos=(0, nuca.y + 0.02, nuca.z + 0.07), rot=(-12, 0, 0))


L.principal(__file__, construir)
