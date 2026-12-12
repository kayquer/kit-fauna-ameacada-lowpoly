"""Águia-cinzenta pousada num galho: águia grande toda cinza, de topete pontudo na nuca, asas longas de pontas mais escuras, cauda curta preta com uma faixa e a ponta brancas, coxas emplumadas e pés amarelos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Urubitinga coronata'
NOME = 'Águia-cinzenta'
NOME_EN = 'Chaco eagle'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.8


def construir():
    comp = 0.8 * 0.7 * 0.7
    G = M.rapina(0.8, 'cinza_aguia', cauda_frac=0.3, cabeca='cinza_aguia', cab_r=comp * 0.2,
                 asa=dict(ponta='grafite', ponta_ini=0.2, extra=0.32),
                 cauda=dict(cor='preto', cor_ponta='branco', frac_ponta=0.82),
                 pernas=dict(r=comp * 0.05, pe=comp * 0.3), apoio_r=comp * 0.08, apoio_comp=comp * 1.4)
    M.calcas(G, 'cinza_aguia')
    M.faixa_cauda(G, 0.4, 0.55, 'branco')
    M.crista(G, 'grafite', comp=2.3, alt=1.3, pontas=1, el=60, frente=0.2)   # topete pontudo na nuca
    M.olhos_por_cima(G)


L.principal(__file__, construir)
