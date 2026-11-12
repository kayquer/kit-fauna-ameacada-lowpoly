"""Jararacuçu enrolada, grande e grossa, com a cabeça triangular erguida: corpo amarelo com grandes manchas pretas nos flancos e no dorso, cabeça amarela de topo preto e faixa preta atrás do olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Bothrops jararacussu'
NOME = 'Jararacuçu'
NOME_EN = 'Jararacussu'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.8


def construir():
    r = 0.06
    pts = M.caminho_enrolado(r, voltas=2.0, alt=r * 2.9)
    tr, cab = M.serpente(pts, r, 'repteis_amarelo_cobra', cabeca='vibora')
    M.desenho(tr, 'trapezios', 'preto', n=14, f0=0.07, f1=0.92, tam=1.6)
    M.desenho(tr, 'dorso', 'preto', n=14, f0=0.1, f1=0.95, tam=0.8)
    M.topo_cabeca(cab, 'preto', tam=(0.55, 0.55), avanco=-0.05)
    M.faixa_olho(cab, 'preto', larg=0.3)


L.principal(__file__, construir)
