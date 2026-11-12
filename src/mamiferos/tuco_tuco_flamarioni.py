"""Tuco-tuco (Ctenomys flamarioni) em pé: roedor escavador das dunas, cor de areia clara, corpo cilíndrico, cabeça grande, orelhas minúsculas, incisivos alaranjados à mostra, garras fortes e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Ctenomys flamarioni'
NOME = 'Tuco-tuco'
NOME_EN = "Flamarion's tuco-tuco"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.32


def construir():
    perfil = ((0.0, 0.7, 0.7, 0.0), (0.15, 0.95, 0.95, 0.0), (0.55, 1.0, 1.0, 0.0), (0.85, 0.95, 0.92, 0.0),
              (1.0, 0.55, 0.55, -0.01))
    info = M.roedor('mamiferos_gerais_areia_duna', comp=0.55, alt=0.11, rx=0.11, rz=0.1, ventre='creme',
                    perna_r=0.024, cab_comp=0.17, cab_r=0.1, focinho=0.3, r_focinho=0.055, cab_ang=6,
                    nariz='pele_rosa', orelha=(0.018, 0.014), orelha_cor='mamiferos_gerais_areia_duna',
                    cauda_comp=0.14, cauda_r=0.016, cauda_ang=15, cauda_curva=5, perfil=perfil,
                    pe=(0.05, 0.075, 0.016), cor_pe='pele_rosa', larg_cab=1.1)
    M.incisivos(info['cab'])
    # garras dianteiras
    for sx in (1, -1):
        L.cano((0.07 * sx, -0.22, 0.012), (0.07 * sx, -0.26, 0.0), 0.012, 'bico_claro', lados=3, r2=0.0)


L.principal(__file__, construir)
