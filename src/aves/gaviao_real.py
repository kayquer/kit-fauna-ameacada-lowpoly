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
    G = M.rapina(1.0, 'cinza_ardosia', ventre='branco', ventre_esc=(0.95, 0.8), cabeca='cinza_harpia',
                 larg=comp * 0.36, alt=comp * 0.34, cab_r=comp * 0.27, cab_esc=(1.0, 1.05, 0.95),
                 bico=dict(comp=comp * 0.2, r=comp * 0.075), olho=dict(r=0.15, az=50, el=12),
                 asa=dict(ponta='preto', ponta_ini=0.25),
                 pernas=dict(r=comp * 0.075, pe=comp * 0.4, afast=0.4), apoio_r=comp * 0.1, apoio_comp=comp * 1.6)
    M.calcas(G, 'branco', comp_frac=0.6, r=G['larg'] * 0.38)
    # crista dupla: duas lâminas pretas largas abertas em V no alto da cabeça
    r = G['cab_r']
    p, _ = M.ponto_cabeca(G, 0, 75, k=0.75)
    cont = [(-0.35 * r, 0.0), (0.6 * r, 0.0), (1.15 * r, 0.45 * r), (0.95 * r, 0.62 * r), (0.6 * r, 0.85 * r), (0.05 * r, 0.55 * r)]
    for s in (1, -1):
        L.lamina(cont, r * 0.16, 'preto', pos=(p.x + s * r * 0.22, p.y, p.z), rot=(-5, s * 34, 0), nome='crista')
    for a in (-90, -62, -34):
        M.mancha_corpo(G, a, 0.3, (0.6, 0.38, 0.08), 'preto', k=1.0)          # faixa preta larga do peito
    M.faixa_cauda(G, 0.25, 0.38, 'preto')
    M.faixa_cauda(G, 0.55, 0.68, 'preto')
    M.faixa_cauda(G, 0.85, 1.0, 'preto')
    M.olhos_por_cima(G)

L.principal(__file__, construir)
