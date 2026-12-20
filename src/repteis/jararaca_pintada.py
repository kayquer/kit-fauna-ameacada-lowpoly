"""Jararaca-pintada enrolada com a cabeça triangular pousada sobre as voltas: corpo pardo-acinzentado com manchas escuras em trapézio de borda clara nos flancos e faixa escura atrás do olho."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Bothrops diporus'
NOME = 'Jararaca-pintada'
NOME_EN = 'Painted lancehead'
CATEGORIA = 'LC'
TAMANHO_REAL = 0.9


def construir():
    r = 0.05
    pts = M.caminho_enrolado(r, voltas=1.7)
    tr, cab = M.serpente(pts, r, 'repteis_jararaca', cabeca='vibora')
    M.desenho(tr, 'trapezios', 'repteis_jararaca_escuro', n=13, f0=0.08, f1=0.93, cor2='repteis_jararaca_clara', tam=1.3)
    M.faixa_olho(cab, 'repteis_jararaca_escuro')


L.principal(__file__, construir)
