"""Cobra-da-terra-dos-brejos em S: cobrinha cilíndrica de cabeça pequena e rombuda que mal se destaca do pescoço, marrom-avermelhada lisa com pontinhos escuros no dorso e cauda curta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Atractus ronnie'
NOME = 'Cobra-da-terra-dos-brejos'
NOME_EN = "Ronnie's ground snake"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.4


def construir():
    r = 0.035
    pts = M.caminho_s(1.0, 0.23, ondas=1.3, raio=r, n=24, fase=0.4)
    tr, cab = M.serpente(pts, r, 'repteis_tijolo', cabeca='colubrideo', pescoco=0.92, cauda=0.1, ponta=0.25)
    M.desenho(tr, 'pintas', 'marrom_escuro', n=12, f0=0.08, f1=0.9, tam=0.8)
    M.topo_cabeca(cab, 'marrom_escuro', tam=(0.55, 0.5), avanco=-0.05)


L.principal(__file__, construir)
