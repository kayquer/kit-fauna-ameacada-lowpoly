"""Jacupiranga em pé no chão: jacu de coroa e topete brancos, pescoço e partes de baixo castanho-avermelhados, asas e cauda longa cinza-oliva escuras, barbela vermelha e pernas rosadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Penelope pileata'
NOME = 'Jacupiranga'
NOME_EN = 'White-crested guan'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.8


def construir():
    G = M.cracideo(0.8, 'ferrugem', cabeca='ferrugem', pesc_cor='ferrugem',
                   asa=dict(cor='cinza_ardosia', ponta='grafite', ponta_ini=0.2), cauda=dict(cor='cinza_ardosia'),
                   pernas=dict(cor='pele_rosa'))
    M.capuz(G, 'branco', dy=0.05, dz=0.3)                                    # coroa branca
    M.crista(G, 'branco', comp=1.2, alt=0.55, pontas=2, el=75, frente=0.0)   # topete branco
    M.barbela(G, 'vermelho')
    M.mancha_cabeca(G, 60, 0, (0.45, 0.6, 0.12), 'cinza')                    # face nua
    M.mancha_corpo(G, 90, 0.05, (0.8, 1.3, 0.3), 'cinza_ardosia', par=False, k=0.98)   # manto escuro
    M.olhos_por_cima(G)


L.principal(__file__, construir)
