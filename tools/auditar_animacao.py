"""Inspeciona a estrutura de animação dos GLBs sem abrir o Blender."""
import json
import struct
from collections import Counter
from pathlib import Path

MODELOS = Path(__file__).resolve().parents[1] / 'models'


def estrutura(arquivo):
    with arquivo.open('rb') as glb:
        magic, versao, total, tamanho, tipo = struct.unpack('<4sIII4s', glb.read(20))
        if (magic, versao, tipo) != (b'glTF', 2, b'JSON') or total != arquivo.stat().st_size:
            raise ValueError(f'Cabeçalho GLB inválido em {arquivo}')
        dados = json.loads(glb.read(tamanho))
    return tuple(len(dados.get(k, [])) for k in ('nodes', 'meshes', 'skins', 'animations'))


if __name__ == '__main__':
    catalogo = json.loads((MODELOS / 'catalogo.json').read_text(encoding='utf-8'))
    perfis = Counter(estrutura(MODELOS / (chave + '.glb')) for chave in catalogo)
    print(f'{len(catalogo)} modelos do catálogo')
    for (nos, malhas, skins, clips), quantidade in perfis.most_common():
        print(f'{quantidade} modelos: nodes={nos}, meshes={malhas}, skins={skins}, animations={clips}')
