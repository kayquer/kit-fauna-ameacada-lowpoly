"""Baleia-fin nadando: rorqual longo e esguio de dorso cinza-escuro e ventre branco, cabeça em V com a mandíbula direita branca (assimétrica) e nadadeira dorsal alta e curvada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Balaenoptera physalus'
NOME = 'Baleia-fin'
NOME_EN = 'Fin whale'
CATEGORIA = 'EN'
TAMANHO_REAL = 22.0


def construir():
    cor = 'mamiferos_gerais_baleia_escura'
    perfil = [(-1.0, 0.3, 0.04, 0.03), (-0.88, 0.31, 0.09, 0.07), (-0.65, 0.32, 0.14, 0.13), (-0.25, 0.33, 0.15, 0.15),
              (0.2, 0.33, 0.12, 0.12), (0.6, 0.31, 0.055, 0.06), (0.86, 0.29, 0.022, 0.025)]
    M.corpo_aquatico(perfil, cor, ventre='branco', ventre_dz=0.4, ventre_esc=(0.85, 0.68))
    # mandíbula direita branca (assimetria característica) e esquerda escura
    L.tubo([(0.045, -0.98, 0.29), (0.08, -0.85, 0.28), (0.11, -0.65, 0.27)], [(0.012, 0.02), (0.02, 0.035),
                                                                             (0.02, 0.04)], 'branco', lados=4)
    L.tubo([(-0.045, -0.98, 0.29), (-0.08, -0.85, 0.28), (-0.11, -0.65, 0.27)], [(0.012, 0.02), (0.02, 0.035),
                                                                                (0.02, 0.04)], cor, lados=4)
    # chevron claro atrás da cabeça
    L.mancha((0.1, -0.5, 0.43), (0.02, 0.08, 0.01), 'cinza', rot=(0, 40, 20))
    M.dorsal((0, 0.42, 0.42), 0.11, 0.08, cor, esp=0.015)
    M.peitorais((0.12, -0.5, 0.23), 0.17, 0.05, cor, cai=30, recua=40, esp=0.015)
    M.caudal((0, 0.83, 0.29), 0.44, 0.17, cor, esp=0.015)
    L.olhos((0.13, -0.72, 0.29), 0.011)


L.principal(__file__, construir)
