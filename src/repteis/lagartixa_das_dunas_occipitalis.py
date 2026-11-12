"""Lagartixa-das-dunas (Liolaemus occipitalis) rente à areia: lagartixa pequena cor de areia com pares de manchinhas escuras de borda branca no dorso, cabeça curta e cauda afinando."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import repteis as M  # noqa: E402

ESPECIE = 'Liolaemus occipitalis'
NOME = 'Lagartixa-das-dunas'
NOME_EN = 'Occipital tree iguana'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.15


def construir():
    c = M.lagarto('repteis_areia', cor_cauda='repteis_areia', larg=0.13, alt=0.08, cab_comp=0.23, cab_larg=0.11, focinho=0.5,
                  cauda=1.3, curva=0.3, perna=0.95)
    t = c['tronco']
    M.pintas(t, 6, 'repteis_areia_escura', 0.018, angs=(55, 125), f0=0.05, f1=0.95, semente=0)
    M.pintas(t, 6, 'repteis_areia_escura', 0.018, angs=(55, 125), f0=0.05, f1=0.95, semente=1)
    M.pintas(t, 6, 'branco', 0.009, angs=(75, 105, 30, 150), f0=0.1, f1=1.0, semente=0)
    M.faixas_dorso(c['cauda'], 5, 'repteis_areia_escura', f0=0.05, f1=0.7, larg=0.5)


L.principal(__file__, construir)
