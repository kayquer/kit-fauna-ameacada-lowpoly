"""Ararajuba pousada num galho: plumagem toda amarelo-ouro com as penas de voo das asas verde-escuras, bico grande cor de marfim, anel claro no olho e cauda longa amarela."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Guaruba guarouba'
NOME = 'Ararajuba'
NOME_EN = 'Golden parakeet'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.34


def construir():
    M.ave(comp=0.17, larg=0.052, alt=0.056, incl=55, dorso="amarelo_ouro", cabeca="amarelo_ouro", cab_r=0.035,
          bico=dict(comp=0.036, r=0.019, ang=30, curva=80, cor='bico_claro', mand='bico_claro', el=-12),
          olho=dict(anel='bico_claro', anel_r=0.3),
          asa=dict(cor='amarelo_ouro', ponta='verde_escuro', extra=0.18, ponta_ini=0.12),
          cauda=dict(comp=0.16, larg=0.02, ponta=0.022, forma='cunha', cor='amarelo_ouro'),
          pernas=dict(alt=0.022, r=0.006, cor='pele_rosa', pe=0.026), apoio='galho')


L.principal(__file__, construir)
