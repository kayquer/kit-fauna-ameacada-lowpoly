"""Preguiça-de-coleira pendurada de costas sob um galho: pelagem pardo-clara, coleira de pelos pretos longos em volta do pescoço e ombros, cara clara e braços longos com garras em gancho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Bradypus torquatus'
NOME = 'Preguiça-de-coleira'
NOME_EN = 'Maned sloth'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.75


def construir():
    zg = 1.0   # altura do galho
    L.cano((0, -0.5, zg), (0, 0.42, zg), 0.035, 'madeira_escura', lados=6)
    # corpo pendurado de barriga para cima
    zc = 0.66
    L.tubo([(0, -0.3, zc + 0.02), (0, -0.12, zc - 0.02), (0, 0.12, zc - 0.03), (0, 0.3, zc + 0.02)],
           [(0.11, 0.1), (0.15, 0.14), (0.15, 0.14), (0.1, 0.1)], 'pardo', lados=8)
    # coleira preta em volta do pescoço e dos ombros
    L.tubo([(0, -0.36, zc + 0.05), (0, -0.28, zc + 0.02), (0, -0.2, zc)], [(0.1, 0.1), (0.135, 0.13), (0.12, 0.115)],
           'preto', lados=8)
    # cabeça redonda olhando para a frente, cara clara com faixa escura nos olhos
    L.esfera(0.085, (0, -0.43, zc + 0.08), 'pardo', escala=(1.0, 0.95, 0.95))
    L.esfera(0.06, (0, -0.48, zc + 0.07), 'bege', escala=(1.05, 0.7, 0.9))
    L.par(L.mancha, (0.035, -0.53, zc + 0.09), (0.022, 0.01, 0.012), 'marrom_escuro')
    L.olhos((0.035, -0.535, zc + 0.09), 0.009)
    L.mancha((0, -0.535, zc + 0.055), (0.014, 0.008, 0.01), 'focinho')
    # braços e pernas longos subindo até o galho, garras curvas em gancho
    for sx in (1, -1):
        L.tubo([(0.1 * sx, -0.22, zc + 0.04), (0.14 * sx, -0.3, zc + 0.2), (0.05 * sx, -0.36, zg - 0.02)],
               [0.045, 0.035, 0.03], 'pardo', lados=5)
        L.tubo([(0.1 * sx, 0.22, zc + 0.03), (0.13 * sx, 0.28, zc + 0.18), (0.05 * sx, 0.3, zg - 0.02)],
               [0.05, 0.038, 0.03], 'pardo', lados=5)
        for yy in (-0.36, 0.3):
            for dy in (-0.02, 0.0, 0.02):
                L.cano((0.05 * sx, yy + dy, zg - 0.02), (0.0, yy + dy, zg + 0.045), 0.007, 'bege', lados=3)
                L.cano((0.0, yy + dy, zg + 0.045), (-0.035 * sx, yy + dy, zg + 0.025), 0.006, 'bege', lados=3, r2=0.0)
    # rabo curto
    L.cano((0, 0.3, zc + 0.01), (0, 0.36, zc - 0.01), 0.025, 'pardo', lados=4, r2=0.01)


L.principal(__file__, construir)
