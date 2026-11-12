"""Pirapitinga (Brycon opalinus) nadando: peixe de rio da Mata Atlântica prateado-rosado de dorso cinza, nadadeiras rosa-salmão, faixa preta do pedúnculo ao meio da cauda forcada e adiposa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Brycon opalinus'
NOME = 'Pirapitinga'
NOME_EN = 'Pirapitinga'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.35


def construir():
    c = M.peixe_perca(2.0, 0.34, 0.14, 'peixes_osseos_rosado', ventre='peixes_osseos_prata', dorso='cinza',
                      cauda_tipo='forcada', cauda_comp=0.5, cauda_alt=0.42, cor_nadadeira='peixes_osseos_rosa_salmao',
                      olho=0.04, iris='prata',
                      dorsal_perfil=[(.46, 0), (.5, .6), (.56, .25), (.6, 0)],
                      anal_perfil=[(.62, 0), (.64, .3), (.9, .12), (.92, 0)])
    M.brycon_detalhes(c)
    # faixa escura no pedúnculo
    M.listra(c, 0, 0.55, 1.0, 0.03, 'preto', n=2)


L.principal(__file__, construir)
