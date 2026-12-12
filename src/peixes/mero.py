"""Mero nadando: corpo enorme e robusto pardo-oliva com manchas escuras, cabeça larga de boca grande e nadadeiras arredondadas."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

ESPECIE = 'Epinephelus itajara'
NOME = 'Mero'
NOME_EN = 'Atlantic goliath grouper'
CATEGORIA = 'CR'
TAMANHO_REAL = 2.5


_YS = (-1.0, -0.85, -0.5, 0.0, 0.45, 0.75)
_ZS = (0.5, 0.52, 0.55, 0.55, 0.52, 0.5)
_RS = ((0.08, 0.1), (0.22, 0.24), (0.3, 0.33), (0.28, 0.3), (0.16, 0.18), (0.06, 0.09))


def _na_pele(ang, y, fator):
    """Ponto na pele do corpo (seção interpolada do tubo na posição y), para manchas e olhos não flutuarem."""
    for i in range(len(_YS) - 1):
        if _YS[i] <= y <= _YS[i + 1]:
            t = (y - _YS[i]) / (_YS[i + 1] - _YS[i])
            z = _ZS[i] + (_ZS[i + 1] - _ZS[i]) * t
            rx = _RS[i][0] + (_RS[i + 1][0] - _RS[i][0]) * t
            rz = _RS[i][1] + (_RS[i + 1][1] - _RS[i][1]) * t
            return L.na_superficie((0, z), (rx * fator, rz * fator), ang, y)
    raise ValueError(y)


def construir():
    # corpo: boca (-Y) ao pedúnculo da cauda (+Y), seção alta (rz) e um pouco larga (rx)
    L.tubo([(0, y, z) for y, z in zip(_YS, _ZS)], list(_RS), 'oliva_escuro', lados=8)
    L.tubo([(0, -0.95, 0.42), (0, -0.4, 0.33), (0, 0.4, 0.4)], [(0.12, 0.06), (0.2, 0.08), (0.08, 0.04)],
           'pardo', lados=6)   # ventre mais claro
    # boca grande (lábio escuro)
    L.caixa((0.18, 0.04, 0.04), (0, -1.0, 0.45), 'marrom_escuro')
    L.olhos(_na_pele(40, -0.78, 0.95)[0], 0.03)
    # cauda arredondada
    L.lamina([(0, -0.02), (0.25, -0.22), (0.33, 0.0), (0.25, 0.22), (0, 0.02)], 0.03, 'oliva_escuro',
             pos=(0, 0.72, 0.5))
    # dorsal comprida (espinhosa na frente, mole atrás) e anal
    L.lamina([(-0.45, 0), (-0.3, 0.12), (0.1, 0.1), (0.35, 0.18), (0.5, 0)], 0.03, 'oliva_escuro', pos=(0, 0, 0.8))
    L.lamina([(0.1, 0), (0.3, -0.15), (0.48, -0.05), (0.5, 0)], 0.03, 'oliva_escuro', pos=(0, 0, 0.3))
    # peitorais e pélvicas arredondadas
    L.par(L.lamina, [(0, 0), (0.12, -0.08), (0.24, -0.02), (0.2, 0.05)], 0.02, 'pardo', pos=(0.29, -0.4, 0.45),
          rot=(0, 0, 15))
    L.par(L.lamina, [(0, 0), (0.1, -0.12), (0.18, -0.08)], 0.02, 'marrom_escuro', pos=(0.12, -0.3, 0.26))
    rnd = random.Random(3)
    for _ in range(24):
        y = rnd.uniform(-0.7, 0.5)
        ang = rnd.choice((rnd.uniform(15, 80), rnd.uniform(100, 165)))
        pos, rot = _na_pele(ang, y, 0.95)
        L.mancha(pos, (0.045, 0.06, 0.015), 'marrom_escuro', rot=rot)


L.principal(__file__, construir)
