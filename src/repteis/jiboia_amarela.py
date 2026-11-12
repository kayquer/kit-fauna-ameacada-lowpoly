"""Jiboia-amarela enrolada com a cabeça erguida: corpo amarelo-pardo com grandes manchas marrom-escuras em sela que descem pelos flancos e cabeça larga de boa com focinho rombudo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Corallus cropanii'
NOME = 'Jiboia-amarela'
NOME_EN = "Cropan's boa"
CATEGORIA = 'VU'
TAMANHO_REAL = 1.7


def construir():
    r = 0.05
    pts = M.caminho_enrolado(r, voltas=1.9, alt=r * 3.0)
    tr, cab = M.serpente(pts, r, 'repteis_amarelo_jiboia', cabeca='boide', pescoco=0.55)
    M.desenho(tr, 'sela', 'marrom_escuro', n=15, f0=0.07, f1=0.95, tam=1.2)
    M.topo_cabeca(cab, 'marrom_medio', tam=(0.5, 0.5), avanco=-0.05)


L.principal(__file__, construir)
