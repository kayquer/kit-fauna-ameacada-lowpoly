"""Tubarão-frade nadando de boca escancarada para filtrar plâncton: corpo enorme cinza-pardo, focinho cônico, cinco fendas branquiais gigantes que quase dão a volta na cabeça e cauda em meia-lua com quilha."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
from _moldes import peixes_cartilaginosos as M  # noqa: E402

ESPECIE = 'Cetorhinus maximus'
NOME = 'Tubarão-frade'
NOME_EN = 'Basking shark'
CATEGORIA = 'CR'
TAMANHO_REAL = 10.0


def construir():
    est = M.estacoes(alt=0.18, larg=0.16, focinho=0.2, ponta=0.0, z_focinho=0.03,
                     perfil=(0.55, 0.88, 1.0, 0.88, 0.42), r_ped=0.045)
    cp = M.tubarao('frade', est=est, ventre='cinza', limiar=-0.5,
                   d1=dict(y=-0.28, base=0.3, alt=0.27, recuo=0.11),
                   d2=dict(y=0.32, base=0.07, alt=0.05, recuo=0.03),
                   anal=dict(y=0.36, base=0.07, alt=0.05, recuo=0.03, baixo=True),
                   peitoral=dict(y=-0.5, env=0.34, corda=0.2, queda=24),
                   cauda=dict(sup=0.42, ang_sup=48, inf=0.3, ang_inf=50, larg=0.13, garfo=0.1),
                   olho=(-0.9, 0.015, 30), branquias=False)
    # fendas branquiais enormes, contornando a cabeça
    M.fendas(cp, -0.78, 5, 0.05, alt=0.36, angs=(-55, -10, 35, 70), larg=0.009)
    # boca aberta: grande oval escura na frente, embaixo do focinho
    z, rx, rz = cp.em(-0.86)
    L.mancha((0, -0.87, z - rz * 0.35), (0.11, 0.1, 0.02), M.c('fenda'), rot=(60, 0, 0))
    # quilha do pedúnculo
    zq, rxq, rzq = cp.em(0.55)
    L.prisma([(0, -0.12), (rxq + 0.03, 0.0), (0, 0.1), (-rxq - 0.03, 0.0)], 0.015, (0, 0.56, zq), M.c('frade'),
             eixo='Z')


L.principal(__file__, construir)
