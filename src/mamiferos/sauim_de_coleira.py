"""Sauim-de-coleira de pé nas quatro patas: cabeça nua toda preta com orelhas grandes, coleira, peito e braços brancos, dorso e pernas castanhos e cauda longa caída."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_primatas as M  # noqa: E402

ESPECIE = 'Saguinus bicolor'
NOME = 'Sauim-de-coleira'
NOME_EN = 'Pied tamarin'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.6


def construir():
    A = M.primata(corpo=0.24, alt=0.14, larg=0.064, espes=0.068, cabeca=0.066, esc_cab=(0.95, 1.05, 1.0),
                  membro=0.015, cauda_comp=0.5, cauda_r=0.021, cauda_forma='pendente',
                  dorso='branco', garupa='castanho', braco='branco', coxa='castanho', cab='preto', rosto='preto',
                  cauda_cor='castanho', cauda_ponta='marrom_escuro', ponta_frac=0.3, orelha='preto',
                  orelha_tam=0.5)
    # coleira branca larga entre a cabeça nua e os ombros
    _, hy, hz = A['c']
    L.tubo([(0, hy + 0.5 * A['r'], hz - 0.15 * A['r']), (0, A['ys'], A['zs'] + 0.02)],
           [(0.8 * A['r'], 0.8 * A['r']), (A['larg'] * 1.05, A['espes'] * 1.05)], 'branco', lados=6)


L.principal(__file__, construir)
