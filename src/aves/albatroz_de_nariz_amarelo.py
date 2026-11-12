"""Albatroz-de-nariz-amarelo planando de asas abertas: asas estreitas e dorso cinza-escuros, corpo branco, cabeça cinza-clara, bico preto com a faixa amarela no alto e na ponta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import aves_nao_passeriformes as M  # noqa: E402

ESPECIE = 'Thalassarche chlororhynchos'
NOME = 'Albatroz-de-nariz-amarelo'
NOME_EN = 'Atlantic yellow-nosed albatross'
CATEGORIA = 'EN'
TAMANHO_REAL = 2.0


def construir():
    G = M.ave_voo(comp=0.5, larg=0.085, alt=0.08, env=1.0, corda=0.14, dorso='branco', asa_cor='grafite',
                  cabeca='cinza_claro', cab_r=0.058, bico=dict(comp=0.11, r=0.018, ang=6, curva=25, alt=1.3, cor='preto'),
                  pulso=0.4, pulso_avanco=0.05, recuo=0.5, estreita=0.8, diedro=3,
                  cauda=dict(comp=0.13, larg=0.04, ponta=0.045, forma='leque', cor='grafite'))
    M.mancha_corpo(G, 90, 0.05, (0.75, 0.9, 0.25), 'grafite', par=False, k=0.95)   # manto escuro entre as asas
    L.cano(tuple(G['bico_base'] + M.Vector((0, 0.0, 0.016))), tuple(G['bico_ponta'] + M.Vector((0, 0.004, 0.006))),
           0.007, 'amarelo_ouro', lados=4)                     # cúlmen amarelo
    M.mancha_cabeca(G, 62, 12, (0.35, 0.5, 0.1), 'cinza')     # sombra ao redor do olho


L.principal(__file__, construir)
