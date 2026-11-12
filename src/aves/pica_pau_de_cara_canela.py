"""Pica-pau-de-cara-canela agarrado a um tronco: crista vermelha pontuda, cara canela, bigode vermelho, listra clara do pescoço ao dorso, dorso preto com uropígio claro e partes de baixo barradas de preto e bege."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Celeus galeatus'
NOME = 'Pica-pau-de-cara-canela'
NOME_EN = 'Helmeted woodpecker'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.27


def construir():
    G = M.ave(comp=0.13, larg=0.036, alt=0.038, incl=72, dorso='preto', ventre='bege', ventre_esc=(0.95, 0.75),
              cabeca='canela', cab_r=0.025, cab_esc=(0.9, 1.15, 0.95), pescoco=0.02, pesc_ang=70, pesc_cor='canela',
              bico=dict(comp=0.032, r=0.006, ang=-30, cor='grafite'),
              asa=dict(cor='preto', extra=0.15, ponta='marrom_escuro', ponta_ini=0.2),
              cauda=dict(comp=0.09, larg=0.012, ponta=0.012, forma='cunha', cor='preto', ang=100, desl=-0.2),
              z_corpo=0.15)
    C = G['C']
    yt = C.y - 0.038 - 0.048
    L.cilindro(0.042, 0.29, (0, yt, 0), 'madeira', lados=8, nome='tronco')   # tronco onde se agarra
    for s in (1, -1):
        L.cano((s * 0.012, C.y - 0.02, C.z - 0.03), (s * 0.014, yt + 0.042, C.z - 0.045), 0.0035, 'cinza', lados=4)
    M.crista(G, 'vermelho', comp=1.4, alt=1.0, pontas=1, el=75, frente=-0.3)  # crista vermelha
    M.mancha_cabeca(G, 35, -30, (0.3, 0.6, 0.1), 'vermelho', ao_longo=(0, -1, -0.5))   # bigode vermelho
    M.mancha_cabeca(G, 115, -25, (0.3, 0.9, 0.1), 'bege')                     # listra clara do pescoço
    M.mancha_corpo(G, 90, -0.38, (0.5, 0.4, 0.2), 'bege', par=False, k=1.02)  # uropígio claro
    for s in (0.25, 0.1, -0.05, -0.2):
        for a in (-90, -50):
            M.mancha_corpo(G, a, s, (0.35, 0.06, 0.06), 'preto')             # barrado do ventre


L.principal(__file__, construir)
