"""Tamanduá-bandeira em pé: focinho tubular muito comprido, faixa diagonal preta debruada de branco do peito ao dorso, patas dianteiras claras com garras e enorme cauda peluda em bandeira."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import mamiferos_gerais as M  # noqa: E402

ESPECIE = 'Myrmecophaga tridactyla'
NOME = 'Tamanduá-bandeira'
NOME_EN = 'Giant anteater'
CATEGORIA = 'VU'
TAMANHO_REAL = 2.0


def construir():
    perfil = ((0.0, 0.55, 0.6, -0.03), (0.15, 0.9, 0.95, 0.0), (0.5, 1.0, 1.0, 0.02), (0.85, 1.0, 1.0, 0.0),
              (1.0, 0.6, 0.65, -0.02))
    info = M.tronco(0.85, 0.42, 0.13, 0.2, 'cinza', perfil=perfil, ventre='grafite')
    # patas: dianteiras claras com mancha preta no punho, traseiras escuras
    M.pernas(info, 0.045, 'cinza_claro', cor_inf='cinza_claro', pe=(0.07, 0.09, 0.035), cor_pe='grafite',
             so='dianteiras',
             afast=0.6)
    M.pernas(info, 0.05, 'grafite', pe=(0.07, 0.1, 0.035), cor_pe='preto', so='traseiras', afast=0.6)
    for sx in (1, -1):
        L.mancha((0.078 * sx, M.y_de(info, 0.14) - 0.01, 0.13), (0.03, 0.035, 0.03), 'preto')
    # cabeça: focinho tubular longo saindo do peito
    ch = M.cabeca((0, M.y_de(info, 0.02), 0.45), 0.5, 0.075, 'cinza', ang=22, focinho=0.7, r_focinho=0.03,
                  nariz='preto', r_olho=0.012, larg=0.85, alto=1.0, olho_pos=0.2)
    c = ch['cranio']
    M.orelhas((0.045, c.y + 0.03, c.z + 0.05), 0.04, 0.025, 'cinza', tipo='redonda', inclina=20)
    # faixa diagonal preta debruada de branco (peito -> meio do dorso)
    for sx in (1, -1):
        preta, branca = [], []
        for k in range(5):
            t = k / 4
            a = -15 + 95 * t
            a = a if sx == 1 else 180 - a
            preta.append(M.na_pele(info, 0.02 + 0.36 * t, a, 0.97)[0])
            branca.append(M.na_pele(info, 0.1 + 0.36 * t, a - 4 * sx, 0.97)[0])
        L.tubo(preta, [0.03, 0.04, 0.04, 0.035, 0.02], 'preto', lados=4)
        L.tubo(branca, [0.015, 0.02, 0.02, 0.018, 0.01], 'branco', lados=4)
    # cauda em bandeira: placa grossa de pelos longos
    L.lamina([(0.0, 0.06), (0.12, 0.14), (0.42, 0.1), (0.62, -0.06), (0.55, -0.32), (0.3, -0.36), (0.12, -0.2),
              (0.0, -0.05)], 0.045, 'grafite', pos=(0, info['y1'] - 0.02, 0.44))


L.principal(__file__, construir)
