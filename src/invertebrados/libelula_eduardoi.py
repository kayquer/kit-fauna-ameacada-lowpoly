"""Libélula-aeshnídea pousada de asas abertas: grande, marrom-escura, com listras azul-esverdeadas no tórax, olhos azuis e pintas azuis em pares no abdome longo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import invertebrados as M  # noqa: E402

ESPECIE = 'Rhionaeschna eduardoi'
NOME = 'Libélula'
NOME_EN = "Eduardo's darner"
CATEGORIA = 'EN'
TAMANHO_REAL = 0.1


def construir():
    az = 'invertebrados_azul_odonata'
    M.libelula('marrom_escuro', 'marrom_escuro', az, comp=1.45, cor_estigma='marrom_medio',
               manchas=[(t, az, 0.028) for t in (0.14, 0.3, 0.46, 0.62, 0.78, 0.92)])
    L.par(L.mancha, (0.05, -0.32, 0.17), (0.014, 0.06, 0.03), 'turquesa', rot=(0, 0, 25))


L.principal(__file__, construir)
