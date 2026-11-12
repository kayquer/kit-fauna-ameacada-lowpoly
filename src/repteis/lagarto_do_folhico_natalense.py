"""Lagarto-do-folhiço-natalense sobre a folha: geco minúsculo marrom-escuro com uma faixa clara em meia-lua atrás da cabeça e listras claras no focinho, cauda grossa e patas curtas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Coleodactylus natalensis'
NOME = 'Lagarto-do-folhiço-natalense'
NOME_EN = 'Natal leaf-litter gecko'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.05


def construir():
    c = M.lagarto('marrom_escuro', cor_cabeca='marrom_escuro', cor_cauda='marrom_medio', larg=0.13, alt=0.085, cab_comp=0.27,
                  cab_larg=0.115, focinho=0.5, cauda=1.0, curva=0.3, perna=0.8, olho=0.024)
    for ang in (30, 90, 150):
        M.mancha_em(c['tronco'], 0.06, ang, (0.035, 0.018, 0.012), 'bege')
    for ang in (45, 135):
        M.mancha_em(c['cabeca'], 0.45, ang, (0.012, 0.05, 0.008), 'bege')
    M.pintas(c['tronco'], 5, 'marrom_medio', 0.014, angs=(60, 120), f0=0.2)


L.principal(__file__, construir)
