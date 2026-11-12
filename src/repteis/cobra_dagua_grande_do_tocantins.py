"""Cobra-d’água-grande-do-tocantins em S com a cabeça erguida: serpente enorme e grossa, amarelo-oliva com grandes manchas pretas no dorso e nos flancos, cabeça amarela com faixa preta atrás do olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Hydrodynastes melanogigas'
NOME = 'Cobra-d’água-grande-do-tocantins'
NOME_EN = 'Tocantins giant false water cobra'
CATEGORIA = 'EN'
TAMANHO_REAL = 2.5


def construir():
    r = 0.032
    pts = M.caminho_s(1.0, 0.27, ondas=1.6, raio=r, n=28, ergue=0.06)
    tr, cab = M.serpente(pts, r, 'repteis_oliva_amarelo', cabeca='colubrideo', cor_cabeca='repteis_amarelo_cobra', cauda=0.22)
    M.desenho(tr, 'sela', 'preto', n=14, f0=0.08, f1=0.96, tam=1.1)
    M.faixa_olho(cab, 'preto', larg=0.25)
    M.topo_cabeca(cab, 'repteis_oliva_cobra', tam=(0.5, 0.45), avanco=-0.1)


L.principal(__file__, construir)
