"""Calango (Tropidurus erythrocephalus) erguido sobre as patas dianteiras: cabeça vermelho-alaranjada vivíssima, corpo cinza-pardo salpicado de escuro e claro e mancha preta no ombro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Tropidurus erythrocephalus'
NOME = 'Calango'
NOME_EN = 'Red-headed lava lizard'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.25


def construir():
    c = M.lagarto('repteis_calango', cor_cabeca='repteis_coral', erguido=0.08, cauda=1.5, curva=0.3)
    M.pintas(c['tronco'], 6, 'repteis_calango_escuro', 0.018, angs=(40, 90, 140))
    M.pintas(c['tronco'], 5, 'bege', 0.012, angs=(65, 115), semente=0)
    for ang in (20, 160):
        M.mancha_em(c['tronco'], 0.06, ang, (0.02, 0.04, 0.012), 'preto')
    M.faixas_dorso(c['cauda'], 6, 'repteis_calango_escuro', f0=0.05, f1=0.7)


L.principal(__file__, construir)
