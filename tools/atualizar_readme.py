"""
Reescreve o catálogo dos READMEs (entre <!-- catalogo:inicio --> e <!-- catalogo:fim -->) a partir de
models/catalogo.json, que o src/gerar_todos.py grava. Rodar com Python 3 comum (não precisa do Blender):

    py -3 tools/atualizar_readme.py

- README.md (inglês, principal): NOME_EN de cada script.
- README.pt-BR.md (português): NOME e primeira frase da docstring.
Também regrava a lista de modelos do llms.txt (entre as mesmas marcas).
"""
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GRUPOS = [
    ('mamiferos', 'Mamíferos', 'Mammals'),
    ('aves', 'Aves', 'Birds'),
    ('repteis', 'Répteis', 'Reptiles'),
    ('anfibios', 'Anfíbios', 'Amphibians'),
    ('peixes', 'Peixes', 'Fishes'),
    ('invertebrados', 'Invertebrados', 'Invertebrates'),
]
AMEACA = {
    'en': {'CR': 'Critically Endangered', 'EN': 'Endangered', 'VU': 'Vulnerable', 'LC': 'Least Concern', 'DD': 'Data Deficient'},
    'pt': {'CR': 'Criticamente em Perigo', 'EN': 'Em Perigo', 'VU': 'Vulnerável', 'LC': 'Menos Preocupante', 'DD': 'Dados Insuficientes'},
}

TEXTOS = {
    'en': {'arquivo': 'README.md', 'total': '**{n} species** in {c} groups. {risk} threatened ({CR} CR, {EN} EN, {VU} VU) and {extra} supplementary ({LC} LC, {DD} DD).',
           'cabecalho': ['| | Model | Species | Status | Real size | Tris |', '|---|---|---|:---:|---:|---:|'],
           'img': 'Low poly 3D models of threatened Brazilian {x}'},
    'pt': {'arquivo': 'README.pt-BR.md', 'total': '**{n} espécies** em {c} grupos. {risk} ameaçadas ({CR} CR, {EN} EN, {VU} VU) e {extra} complementares ({LC} LC, {DD} DD).',
           'cabecalho': ['| | Modelo | Espécie | Categoria | Tamanho real | Tris |', '|---|---|---|:---:|---:|---:|'],
           'img': 'Modelos 3D low poly de {x} ameaçados do Brasil'},
}


def tamanho(m, lingua):
    t = m['tamanho_real_m']
    txt = f'{t * 100:.0f} cm' if t < 1 else f'{t:.1f} m'
    return txt.replace('.', ',') if lingua == 'pt' else txt


def substituir(caminho, linhas):
    texto = open(caminho, encoding='utf-8').read()
    novo = re.sub(r'(<!-- catalogo:inicio -->\n).*?(<!-- catalogo:fim -->)',
                  lambda m: m.group(1) + '\n'.join(linhas) + '\n' + m.group(2), texto, flags=re.S)
    open(caminho, 'w', encoding='utf-8', newline='\n').write(novo)


def main():
    catalogo = json.load(open(os.path.join(RAIZ, 'models', 'catalogo.json'), encoding='utf-8'))
    por_cat = {}
    for m in catalogo.values():
        por_cat.setdefault(m['categoria'], []).append(m)
    total = len(catalogo)
    cont = {k: sum(1 for m in catalogo.values() if m['ameaca'].startswith(k)) for k in AMEACA['pt']}

    for lingua, t in TEXTOS.items():
        linhas = [t['total'].format(n=total, c=len(por_cat), risk=total-cont['LC']-cont['DD'],
                                    extra=cont['LC']+cont['DD'], **cont), '']
        for cat, pt, en in GRUPOS:
            itens = sorted(por_cat.get(cat, []), key=lambda m: m['id'])
            if not itens:
                continue
            titulo = f'{en} · {pt}' if lingua == 'en' else f'{pt} · {en}'
            linhas += [f'### {titulo} ({len(itens)})', '']
            if os.path.exists(os.path.join(RAIZ, 'previews', cat + '.jpg')):
                x = en.lower() if lingua == 'en' else pt.lower()
                linhas += [f'![{t["img"].format(x=x)}](previews/{cat}.jpg)', '']
            linhas += t['cabecalho']
            for m in itens:
                chave = f'{cat}/{m["id"]}'
                nome = m['nome_en'] if lingua == 'en' else m['nome']
                cat_ameaca = m['ameaca'].split()[0]
                status = f'<abbr title="{AMEACA[lingua][cat_ameaca]}">{m["ameaca"]}</abbr>'
                especie = f'*{m["especie"]}*'
                if m.get('inaturalist'):
                    especie = f'[{especie}]({m["inaturalist"]})'
                mini = f'previews/{cat}/{m["id"]}.jpg'
                img = (f'<img src="{mini}" width="110" alt="{nome} ({m["especie"]}) low poly">'
                       if os.path.exists(os.path.join(RAIZ, mini)) else '')
                linhas.append(f'| {img} | [**{nome}**](models/{chave}.glb)<br>`{m["id"]}` | {especie} | {status} | '
                              f'{tamanho(m, lingua)} | {m["tris"]} |')
            linhas.append('')
        substituir(os.path.join(RAIZ, t['arquivo']), linhas)

    llms = os.path.join(RAIZ, 'llms.txt')
    if os.path.exists(llms):
        linhas = []
        for cat, pt, en in GRUPOS:
            itens = sorted(por_cat.get(cat, []), key=lambda m: m['id'])
            if itens:
                linhas.append(f'- {en} ({pt}): ' + '; '.join(
                    f'`models/{cat}/{m["id"]}.glb` {m["nome_en"]} ({m["especie"]}, {m["ameaca"]})' for m in itens))
        substituir(llms, linhas)
    print('READMEs atualizados:', total, 'modelos')


if __name__ == '__main__':
    main()
