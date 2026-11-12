"""Murucututu pousado num galho: coruja grande de cabeça redonda marrom-escura com "óculos" brancos nas sobrancelhas e na garganta, olhos amarelo-alaranjados, faixa marrom no peito e ventre ocre."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Pulsatrix perspicillata pulsatrix'
NOME = 'Murucututu'
NOME_EN = 'Spectacled owl'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.48


def construir():
    comp = 0.48 * 0.7 * 0.7
    G = M.rapina(0.48, 'marrom_escuro', cauda_frac=0.3, ventre='ocre', ventre_esc=(0.95, 0.8), incl=68,
                 cab_r=comp * 0.33, cab_esc=(1.05, 0.9, 0.95),
                 bico=dict(comp=comp * 0.09, r=comp * 0.035, cor='bico_claro', el=-12),
                 olho=dict(cor='amarelo_ouro', iris=True, r=0.2, az=32, el=8),
                 asa=dict(extra=0.12, ponta='pardo_escuro', ponta_ini=0.3),
                 pernas=dict(alt=comp * 0.12, cor='bege'), apoio_r=comp * 0.08, apoio_comp=comp * 1.3)
    M.calcas(G, 'ocre', comp_frac=0.6)
    M.mancha_cabeca(G, 30, 30, (0.42, 0.18, 0.1), 'branco', ao_longo=(1, 0, 0))   # sobrancelhas brancas
    M.mancha_cabeca(G, 0, -42, (0.55, 0.3, 0.12), 'branco', par=False)           # garganta branca
    M.mancha_cabeca(G, 18, 10, (0.12, 0.35, 0.08), 'branco')
    for a in (-90, -60, -30):
        M.mancha_corpo(G, a, 0.32, (0.55, 0.35, 0.15), 'marrom_escuro')     # faixa marrom do peito
    M.olhos_por_cima(G)


L.principal(__file__, construir)
