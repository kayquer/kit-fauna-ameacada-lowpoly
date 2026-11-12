"""Jararaca-das-alcatrazes enrolada: jararaca pequena e esguia da ilha, cinza-escura quase uniforme com manchas trapezoidais apagadas e cabeça triangular escura."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Bothrops alcatraz'
NOME = 'Jararaca-das-alcatrazes'
NOME_EN = 'Alcatrazes lancehead'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.5


def construir():
    r = 0.04
    pts = M.caminho_enrolado(r, voltas=1.6, r_int=r * 3.4)
    tr, cab = M.serpente(pts, r, 'repteis_cinza_ilha', cabeca='vibora')
    M.desenho(tr, 'trapezios', 'grafite', n=12, f0=0.08, f1=0.92, tam=1.2)
    M.faixa_olho(cab, 'grafite')


L.principal(__file__, construir)
