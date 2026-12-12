"""Rolinha-do-planalto em pé no chão: rolinha miúda cor de ferrugem com a cabeça mais viva, olhos azuis, pintas azul-escuras nas asas, primárias escuras, cauda ruiva de pontas pretas e pés rosados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Columbina cyanopis'
NOME = 'Rolinha-do-planalto'
NOME_EN = 'Blue-eyed ground dove'
CATEGORIA = 'CR'
TAMANHO_REAL = 0.16


def construir():
    G = M.ave(comp=0.085, larg=0.03, alt=0.03, incl=15, dorso='ferrugem_claro', ventre='canela', ventre_esc=(0.9, 0.7),
              cabeca='ferrugem', cab_r=0.0155, pescoco=0.012, pesc_ang=60,
              bico=dict(comp=0.012, r=0.003, ang=10, cor='grafite'), olho=dict(cor='azul', r=0.2),
              asa=dict(cor='ferrugem_claro', ponta='marrom_escuro', ponta_ini=0.3, extra=0.05),
              cauda=dict(comp=0.055, larg=0.009, ponta=0.013, forma='leque', cor='ferrugem', cor_ponta='preto',
                         frac_ponta=0.75, ang=15),
              pernas=dict(alt=0.016, r=0.0028, cor='pele_rosa', pe=0.016))
    for u, v in ((-0.012, 0.006), (0.004, 0.012), (0.01, -0.002), (-0.004, -0.005)):
        M.faixa_dobrada(G, [(u, v), (u + 0.006, v + 0.001), (u + 0.006, v - 0.004), (u, v - 0.005)], 'azul_escuro')


L.principal(__file__, construir)
