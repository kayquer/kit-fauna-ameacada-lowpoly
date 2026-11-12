# CLAUDE.md

Kit of low poly 3D models (CC0) of Brazilian threatened fauna, one Blender Python script per species. Species and
threat categories come from the *Livro Vermelho da Fauna Brasileira Ameaçada de Extinção* (ICMBio, 2018, vol. I);
the list and references are in `dados/especies.json`. Blender 4.5 LTS:
"C:/Program Files/Blender Foundation/Blender 4.5/blender.exe".

## Commands

- `blender -b --factory-startup --python src/<grupo>/<id>.py` — one model → `models/<grupo>/<id>.glb` (prints `MODELO {tris, kb}`)
- `blender -b --factory-startup --python src/gerar_todos.py [-- grupo ...]` — regenerate + rewrite `models/catalogo.json`
- `blender -b --factory-startup --python src/vitrine.py -- tudo|<grupo> [--cada]` — `previews/<grupo>.jpg` (+ `previews/<grupo>/<id>.jpg`); `-- todos` → `previews/todos.jpg`, renamed to `previews/capa.jpg`
- `py -3 tools/atualizar_readme.py` — rebuild the catalog in `README.md` (English), `README.pt-BR.md` and `llms.txt` from `catalogo.json`; English names come from each script's `NOME_EN`
- After adding/changing models: gerar_todos → vitrine → atualizar_readme, then commit.

## Conventions

- Groups (folders): mamiferos, aves, repteis, anfibios, peixes, invertebrados. File id = common name in snake_case without accents (`onca_pintada`); when two species share a common name, add the epithet (`guariba_belzebul`).
- Every script declares `ESPECIE` (scientific name exactly as in `dados/especies.json`), `NOME`, `NOME_EN` (English common name), `CATEGORIA` (CR/EN/VU from the book), `TAMANHO_REAL` (largest real dimension in meters). First docstring sentence = README description (pt-BR), describing the pose and the field marks that identify the species.
- Model in any units; `lib.exportar` normalizes the largest dimension to 1.0, centers x/y and puts the base on z = 0. Head toward Blender -Y (glTF -Z after export). Land animals standing/perched on z = 0; aquatic animals in swimming pose (the normalization puts their lowest point at 0).
- Budget ≤ 800 triangles and ≤ 150 KB per model. Use `L.mancha` (8 tris) for spots/stripes, `L.olhos`, `L.tubo` (loft) for bodies, tails and necks; avoid `esfera` for small details (20 tris each).
- Flat colors only, from `L.PALETA`. Group-specific colors go in `src/_moldes/<grupo>.py` via `L.PALETA.update({...})`; body-plan helpers shared by a group also go there (`src/_moldes/` is skipped by gerar_todos).
- Low poly classic style (flat color, no textures). The user rejected voxel, watercolor, cel shading and painted textures in the sibling kits; do not propose them.
- No text/letters, no logos, no gore, nothing third-party (no imported models, no photos in the repo; photos are only references, linked in the catalog).
- Never touch or push the Guardião da Água repo from kit work.

## Gotchas

- Known lib limits (worked around in the moldes, not fixed to keep existing geometry stable): `L.tubo` twists when the path tangent flips between -Y and +Y through vertical (seahorse, curled tails); `L.par` mirrors 3D points but not 2D contours (`prisma`/`lamina` profiles); `esfera(sub=1)` faces sit at ~0.78 of the radius, so marks on heads float unless placed at ~0.9 r or the head uses `sub=2`; `_rotacao` is fixed X→Y→Z world order (tilted parts need a matrix in the body frame).

- A `.glb` re-imported into Blender comes back rotated 180°.
- Never run `gerar_todos.py` in parallel (one shared `catalogo.json`); single-model scripts and `vitrine.py -- <grupo>` are fine in parallel across groups.
- Previews are JPEG. To view a render, convert with `ffmpeg -vf scale=1280:-1 -q:v 8` (the RTK hook blocks large images).
- Create scripts with Write, not a bash heredoc (an apostrophe breaks it).
- Triangle costs (lib): box 12; cylinder of n sides 4n−4; cone 2n−2; icosphere sub=1 20; mancha 8; olhos 2×8 (lados=4); tubo 2·lados·(pontos−1) + tampas.
