"""Beija-flor-de-costas-violetas macho pousado num raminho: cabeça e garganta verde-esmeralda, costas e barriga azul-violeta, bico preto reto e cauda azul-escura longa e profundamente bifurcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Thalurania watertonii'
NOME = 'Beija-flor-de-costas-violetas'
NOME_EN = 'Long-tailed woodnymph'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.12


def construir():
    G = M.beija_flor(0.12, 'esmeralda', ventre='roxo_escuro', ventre_esc=(0.95, 0.75),
                     cauda=dict(comp=0.12 * 0.45, forma='bifurcada', cor='azul_escuro', ponta=0.12 * 0.42 * 0.22))
    M.mancha_corpo(G, 90, -0.12, (0.85, 0.9, 0.3), 'roxo_escuro', par=False, k=1.0)   # costas violetas
    M.mancha_corpo(G, 45, -0.1, (0.5, 0.6, 0.2), 'roxo_escuro')


L.principal(__file__, construir)
