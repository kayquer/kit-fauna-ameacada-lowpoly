"""Rato (Kunsia tomentosus) em pé: o maior rato silvestre do Brasil, robusto e escavador, pelagem densa e lanosa cinza-escura, orelhas pequenas, garras dianteiras fortes e cauda curta e grossa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Kunsia tomentosus'
NOME = 'Rato'
NOME_EN = 'Woolly giant rat'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.45


def construir():
    perfil = ((0.0, 0.65, 0.7, 0.0), (0.15, 0.95, 0.95, 0.0), (0.55, 1.0, 1.0, 0.01), (0.85, 0.97, 0.95, 0.0),
              (1.0, 0.6, 0.6, -0.01))
    M.roedor('grafite', comp=0.56, alt=0.12, rx=0.12, rz=0.11, ventre='cinza', perna_r=0.026, cab_comp=0.19,
             cab_r=0.088, focinho=0.35, r_focinho=0.042, nariz='focinho', orelha=(0.03, 0.024), orelha_cor='grafite',
             cauda_comp=0.24, cauda_r=0.02, cauda_cor='cinza', cauda_curva=3, perfil=perfil,
             pe=(0.055, 0.08, 0.016), cor_pe='cinza')
    for sx in (1, -1):
        for dx in (-0.012, 0.012):
            L.cano(((0.074 + dx) * sx, -0.21, 0.012), ((0.074 + dx) * sx, -0.245, 0.0), 0.008, 'bico_claro', lados=3,
                   r2=0.0)


L.principal(__file__, construir)
