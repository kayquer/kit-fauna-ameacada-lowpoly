"""Lagartixa (Gonatodes tapajonicus) macho rente ao chão: geco pequeno de cabeça e parte da frente laranja-avermelhadas com listras amarelas, ocelo branco no ombro e traseiro e cauda pretos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Gonatodes tapajonicus'
NOME = 'Lagartixa'
NOME_EN = 'Tapajós gecko'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.08


def construir():
    c = M.lagarto('repteis_coral', cor_cabeca='laranja_vivo', cor_cauda='preto', larg=0.12, alt=0.08, cab_comp=0.26, cab_larg=0.1,
                  focinho=0.45, cauda=1.15, curva=0.5, perna=1.0, olho=0.022)
    t = c['tronco']
    for f in (0.62, 0.78, 0.92):
        for ang in (20, 55, 90, 125, 160):
            M.mancha_em(t, f, ang, (0.035, 0.05, 0.012), 'preto')
    for ang in (60, 120):
        M.listra(c['cabeca'], 0.1, 1.0, ang, 0.008, 'amarelo_ouro', n=4)
        M.listra(t, 0.0, 0.5, ang, 0.008, 'amarelo_ouro', n=4)
    for ang in (15, 165):
        M.mancha_em(t, 0.12, ang, (0.016, 0.016, 0.012), 'branco')


L.principal(__file__, construir)
