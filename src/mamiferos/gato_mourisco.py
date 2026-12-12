"""Gato-mourisco andando: felino de corpo comprido e baixo como o de uma lontra, pernas curtas, cabeça pequena e achatada de orelhas curtas e redondas, cauda muito longa e pelagem cinza-escura uniforme, sem pintas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Puma yagouaroundi'
NOME = 'Gato-mourisco'
NOME_EN = 'Jaguarundi'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.2


def construir():
    info = M.felino('grafite', ventre='cinza', comp=1.05, alt=0.38, rx=0.12, rz=0.125, perna_r=0.042, cab_r=0.09,
                    cab_comp=0.24, cor_focinho='cinza', nariz='focinho', orelha=(0.04, 0.04), cauda_comp=0.95,
                    cauda_r=0.035, cauda_ang=28, cauda_curva=-6, pescoco=(0.15, 30))
    ch = info['cab']
    # orelhas curtas e arredondadas (o molde põe pontudas; cobre com discos baixos)
    o = ch['nuca']
    M.orelhas((ch['r'] * 0.62, o.y - 0.01, o.z + ch['r'] * 0.55), 0.045, 0.03, 'grafite', tipo='redonda',
              inclina=20, esp=0.012)
    # lábio e queixo um pouco mais claros
    p = ch['base_focinho']
    L.mancha((0, p.y + 0.01, p.z - ch['rf'] * 0.75), (0.03, 0.04, 0.015), 'cinza_claro')


L.principal(__file__, construir)
