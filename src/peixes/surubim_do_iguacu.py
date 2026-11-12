"""Surubim-do-iguaçu nadando: bagre grande cinza-chumbo quase preto, de cabeça larga e achatada, barbilhões longos, ventre claro, adiposa comprida e cauda forcada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Steindachneridion melanodermatum'
NOME = 'Surubim-do-iguaçu'
NOME_EN = 'Iguazu surubim'
CATEGORIA = 'EN'
TAMANHO_REAL = 1.0


def construir():
    c = M.bagre(2.0, 0.24, 0.28, 'grafite', ventre='cinza_claro', cor_nadadeira='preto', barb_comp=0.6,
                olho=0.025, dorsal_alt=0.9, barb_cor='cinza')
    # pintas escuras discretas no dorso
    M.manchas(c, 14, (0.035, 0.035, 0.01), 'preto', -0.7, 0.6, ang=(30, 88), seed=11)


L.principal(__file__, construir)
