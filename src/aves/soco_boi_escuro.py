"""Socó-boi-escuro em pé: garça robusta cinza-ardósia finamente barrada de ocre, boné preto, pescoço grosso com listra branca na frente, bico longo em adaga e pernas esverdeadas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Tigrisoma fasciatum'
NOME = 'Socó-boi-escuro'
NOME_EN = 'Fasciated tiger-heron'
CATEGORIA = 'VU'
TAMANHO_REAL = 0.7


def construir():
    G = M.ave(comp=0.24, larg=0.07, alt=0.075, incl=28, dorso='cinza_ardosia', ventre='cinza', ventre_esc=(0.85, 0.7),
              cabeca='cinza_ardosia', cab_r=0.036, cab_esc=(0.8, 1.3, 0.9), pescoco=0.2, pesc_ang=68, pesc_r=0.03,
              bico=dict(comp=0.1, r=0.011, ang=6, cor='grafite'), olho=dict(cor='amarelo_ouro', iris=True, r=0.2),
              asa=dict(cor='cinza_ardosia', extra=0.05, ponta='grafite', ponta_ini=0.3),
              cauda=dict(comp=0.07, larg=0.03, ponta=0.035, forma='leque', cor='grafite', ang=40),
              pernas=dict(alt=0.17, r=0.009, cor='verde_oliva', pe=0.07, dobra=0.025))
    M.capuz(G, 'preto', dy=0.1, dz=0.25)                                     # boné preto
    M.mancha_cabeca(G, 0, -50, (0.55, 0.7, 0.12), 'branco', par=False)      # garganta branca
    for s in (0.25, 0.1, -0.05, -0.2):
        for a in (90, 55):
            M.mancha_corpo(G, a, s, (0.5, 0.05, 0.06), 'ocre')              # barrado fino
    M.faixa_dobrada(G, [(-0.06, 0.35 * 0.075), (0.1, 0.38 * 0.075), (0.1, 0.33 * 0.075), (-0.06, 0.3 * 0.075)], 'ocre')
    M.faixa_dobrada(G, [(-0.04, 0.0), (0.12, 0.0), (0.12, -0.012), (-0.04, -0.012)], 'ocre')
    M.olhos_por_cima(G)


L.principal(__file__, construir)
