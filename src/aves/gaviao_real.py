"""Gavião-real (harpia) pousado num galho: cabeça cinza com crista dupla preta, faixa preta no peito, ventre branco, dorso e asas cinza-ardósia, coxas brancas, bico preto enorme em gancho e garras amarelas grossas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Harpia harpyja'
NOME = 'Gavião-real'
NOME_EN = 'Harpy eagle'
CATEGORIA = 'VU'
TAMANHO_REAL = 1.0


def construir():
    comp = 1.0 * 0.62 * 0.7
    G = M.rapina(1.0, 'cinza_ardosia', ventre='branco', ventre_esc=(0.92, 0.75), cabeca='cinza_harpia',
                 cab_r=comp * 0.24, bico=dict(comp=comp * 0.17, r=comp * 0.065),
                 asa=dict(ponta='preto', ponta_ini=0.25),
                 pernas=dict(r=comp * 0.06, pe=comp * 0.34), apoio_r=comp * 0.09, apoio_comp=comp * 1.4)
    M.calcas(G, 'branco')
    M.crista(G, 'preto', comp=1.5, alt=0.95, pontas=2, el=80, frente=0.1, esp=comp * 0.24 * 0.55)   # crista dupla
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.3, (0.55, 0.32, 0.15), 'preto')               # faixa preta do peito
    M.faixa_cauda(G, 0.25, 0.38, 'preto')
    M.faixa_cauda(G, 0.55, 0.68, 'preto')
    M.faixa_cauda(G, 0.85, 1.0, 'preto')


L.principal(__file__, construir)
