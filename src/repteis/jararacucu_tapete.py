"""Jararacuçu-tapete em S com a cabeça erguida: corpo bege-claro com grandes manchas marrom-escuras em trapézio que se tocam no dorso, como um tapete, e cabeça triangular parda com faixa escura atrás do olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Bothrops pirajai'
NOME = 'Jararacuçu-tapete'
NOME_EN = "Piraja's lancehead"
CATEGORIA = 'EN'
TAMANHO_REAL = 1.3


def construir():
    r = 0.035
    pts = M.caminho_s(1.0, 0.22, ondas=1.4, raio=r, n=26, ergue=0.05)
    tr, cab = M.serpente(pts, r, 'repteis_jararaca_clara', cabeca='vibora', cor_cabeca='repteis_jararaca')
    M.desenho(tr, 'trapezios', 'marrom_escuro', n=14, f0=0.06, f1=0.93, tam=1.6)
    M.desenho(tr, 'dorso', 'marrom_medio', n=14, f0=0.06, f1=0.93, tam=0.7)
    M.faixa_olho(cab, 'marrom_escuro')


L.principal(__file__, construir)
