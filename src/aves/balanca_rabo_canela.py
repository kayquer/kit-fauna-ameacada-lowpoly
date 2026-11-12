"""Balança-rabo-canela pousado num raminho: beija-flor-eremita de dorso verde-bronze e partes de baixo canela, máscara escura com listra branca atrás do olho, bico longo levemente curvo e cauda arredondada ruiva de faixa preta e pontas brancas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Glaucis dohrnii'
NOME = 'Balança-rabo-canela'
NOME_EN = 'Hook-billed hermit'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.13


def construir():
    G = M.beija_flor(0.13, 'verde_oliva', bico_comp=0.27, ventre='canela', ventre_esc=(0.95, 0.75),
                     bico=dict(curva=22, ang=12, mand='amarelo_claro'),
                     cauda=dict(forma='leque', cor='ferrugem', cor_ponta='branco', frac_ponta=0.88,
                                ponta=0.13 * 0.42 * 0.22))
    M.faixa_cauda(G, 0.62, 0.86, 'preto')
    M.mancha_cabeca(G, 62, -5, (0.45, 0.85, 0.14), 'grafite')                # máscara escura
    M.mancha_cabeca(G, 95, 30, (0.22, 0.7, 0.1), 'branco')                   # listra branca pós-ocular
    M.olhos_por_cima(G)


L.principal(__file__, construir)
