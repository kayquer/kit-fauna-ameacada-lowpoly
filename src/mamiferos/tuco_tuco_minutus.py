"""Tuco-tuco (Ctenomys minutus) em pé: tuco-tuco pequeno das restingas, pardo-acastanhado com dorso mais escuro e ventre creme, cabeça grande, orelhas minúsculas, incisivos alaranjados e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Ctenomys minutus'
NOME = 'Tuco-tuco'
NOME_EN = 'Tiny tuco-tuco'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.27


def construir():
    perfil = ((0.0, 0.7, 0.7, 0.0), (0.15, 0.95, 0.95, 0.0), (0.55, 1.0, 1.0, 0.0), (0.85, 0.95, 0.92, 0.0),
              (1.0, 0.55, 0.55, -0.01))
    info = M.roedor('castanho', comp=0.52, alt=0.105, rx=0.1, rz=0.095, ventre='creme_ventre', perna_r=0.022,
                    cab_comp=0.16, cab_r=0.092, focinho=0.3, r_focinho=0.05, cab_ang=6, nariz='pele_rosa',
                    orelha=(0.016, 0.013), orelha_cor='castanho', cauda_comp=0.13, cauda_r=0.015, cauda_ang=15,
                    cauda_curva=5, perfil=perfil, pe=(0.045, 0.07, 0.015), cor_pe='pele_rosa', larg_cab=1.1)
    M.incisivos(info['cab'])
    L.tubo([M.na_pele(info, f, 90, 0.95)[0] for f in (0.05, 0.5, 0.92)], [(0.035, 0.012), (0.05, 0.016), (0.03, 0.01)],
           'marrom_medio', lados=6)


L.principal(__file__, construir)
