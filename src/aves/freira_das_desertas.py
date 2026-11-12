"""Freira-das-desertas em voo: dorso e asas cinza com um "M" escuro atravessando as asas, boné e mancha escura no olho, testa branca, cauda cinza de ponta escura e bico preto curto e grosso."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pterodroma deserta'
NOME = 'Freira-das-desertas'
NOME_EN = 'Desertas petrel'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.88


def construir():
    G = M.ave_voo(comp=0.22, larg=0.045, alt=0.045, env=0.44, corda=0.1, dorso='cinza', ventre='branco', cab_r=0.036,
                  bico=dict(comp=0.035, r=0.01, ang=4, curva=45, alt=1.3, cor='preto'), pulso=0.42, pulso_avanco=0.15,
                  recuo=0.8, estreita=0.72, diedro=2,
                  cauda=dict(comp=0.09, larg=0.025, ponta=0.03, forma='cunha', cor='cinza', cor_ponta='grafite',
                             frac_ponta=0.65))
    M.faixa_asa(G, 0.55, 1.0, 0.0, 1.0, 'grafite')                        # primárias escuras
    M.faixa_asa(G, 0.1, 0.3, 0.5, 0.75, 'grafite')                        # perna interna do "M"
    M.faixa_asa(G, 0.3, 0.56, 0.2, 0.5, 'grafite')
    M.mancha_cabeca(G, 62, 25, (0.55, 0.75, 0.12), 'grafite')             # máscara escura
    M.mancha_cabeca(G, 0, 15, (0.5, 0.3, 0.12), 'branco', par=False)      # testa branca


L.principal(__file__, construir)
