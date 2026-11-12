"""Tuco-tuco (Ctenomys lami) em pé: tuco-tuco cinza-amarronzado com a cabeça e a nuca mais escuras, ventre claro, orelhas minúsculas, incisivos alaranjados, garras fortes e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Ctenomys lami'
NOME = 'Tuco-tuco'
NOME_EN = 'Lami tuco-tuco'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.28


def construir():
    perfil = ((0.0, 0.7, 0.7, 0.0), (0.15, 0.95, 0.95, 0.0), (0.55, 1.0, 1.0, 0.0), (0.85, 0.95, 0.92, 0.0),
              (1.0, 0.55, 0.55, -0.01))
    info = M.roedor('mamiferos_gerais_cinza_rato', comp=0.54, alt=0.11, rx=0.105, rz=0.1, ventre='bege',
                    perna_r=0.023, cab_comp=0.17, cab_r=0.097, focinho=0.3, r_focinho=0.052, cab_ang=6,
                    nariz='pele_rosa', orelha=(0.016, 0.013), orelha_cor='marrom_medio', cauda_comp=0.13,
                    cauda_r=0.015, cauda_ang=15, cauda_curva=5, perfil=perfil, pe=(0.048, 0.072, 0.015),
                    cor_pe='pele_rosa', larg_cab=1.1)
    ch = info['cab']
    M.incisivos(ch)
    # capuz escuro no alto da cabeça e na nuca
    c = ch['cranio']
    L.mancha((0, c.y + 0.02, c.z + ch['r'] * 0.85), (0.06, 0.08, 0.02), 'marrom_medio')
    L.mancha((0, c.y + 0.1, c.z + ch['r'] * 0.8), (0.05, 0.06, 0.02), 'marrom_medio')
    for sx in (1, -1):
        L.cano((0.075 * sx, -0.22, 0.012), (0.075 * sx, -0.26, 0.0), 0.012, 'bico_claro', lados=3, r2=0.0)


L.principal(__file__, construir)
