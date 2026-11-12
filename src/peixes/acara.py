"""Acará (Gymnogeophagus setequedas) nadando: ciclídeo de corpo alto esverdeado-prateado com fileiras de pintas azul-claras, mancha preta no meio do flanco, testa alta de papa-terra, pélvicas azuladas e dorsal longa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_osseos as M  # noqa: E402

ESPECIE = 'Gymnogeophagus setequedas'
NOME = 'Acará'
NOME_EN = 'Sete Quedas eartheater'
CATEGORIA = 'EN'
TAMANHO_REAL = 0.15


def construir():
    c = M.peixe_perca(2.0, 0.5, 0.18, 'peixes_osseos_oliva_claro', ventre='peixes_osseos_prata', forma='alto',
                      cauda_tipo='truncada', cauda_comp=0.45, cauda_alt=0.4, cor_nadadeira='peixes_osseos_oliva_claro',
                      olho=0.05, iris='amarelo_ouro', peitoral_cor='amarelo_claro',
                      dorsal_perfil=[(.22, 0), (.26, .5), (.75, .6), (.88, .5), (.91, 0)],
                      anal_perfil=[(.64, 0), (.68, .55), (.86, .45), (.89, 0)])
    # testa alta de papa-terra
    y = c.y0 + 0.3
    zc, rx, rz = c.em(y)
    L.esfera(rz * 0.75, (0, y, zc + rz * 0.3), 'peixes_osseos_oliva_claro', escala=(rx / rz * 1.0, 1.2, 1.0))
    # pélvicas com filamento azul
    M.pelvica(c, c.y0 + 0.6, 0.4, 0.38, 'azul_celeste')
    # mancha preta no meio do flanco
    pos, rot = c.sup(28, 0.05)
    L.par(L.mancha, pos, (0.07, 0.07, 0.014), 'preto', rot=rot)
    # fileiras de pintas azul-claras
    M.grade_manchas(c, [-0.4 + 0.16 * i for i in range(8)], [-25, 0, 55], (0.02, 0.02, 0.008), 'azul_celeste')


L.principal(__file__, construir)
