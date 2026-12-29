# Paint your own livery

Every painted panel lies flat on one square picture, 1 mm to a pixel at 4096 × 4096, and none is mirrored. Text you put on the left side stays readable, and a stripe can run on from one panel to the next.

<img src="../media/paint-map.jpg" alt="The template, a finished livery on the map, and the car that wears it" width="100%" />

## By hand

1. Open [`lc-gt3-map-template.png`](../template/lc-gt3-map-template.png) in Photoshop, Affinity, Krita, GIMP or whatever you like. It names the panels and shows which way is forward.
2. Paint on layers above it. Keep [`lc-gt3-map-overlay.png`](../template/lc-gt3-map-overlay.png) on top to see the edges of the panels, and paint a little over them.
3. Hide both and save the picture as `mine.webp` or `mine.png`, 4096 × 4096.

The number on the roof reads from behind the car, the one on the bonnet from the front.

![The template's checker on the car](../template/lc-gt3-map-preview.webp)

### Matt, metal and carbon look

A second picture says how the paint shines. It's optional, 2048 × 2048 is enough, and it has the same name with `_finish` at the end:

| Channel | Meaning | Gloss paint | Matt film | Metal |
| :-- | :-- | :-- | :-- | :-- |
| Red | Clear lacquer on top | 255 | 0 | 0 to 255 |
| Green | Roughness | 77 | 217 | 80 |
| Blue | Metal | 0 | 0 | 255 |

These are the channels glTF uses for clearcoat, roughness and metal, so the picture goes into all three slots as it is.

## Put it on the car

**In a file.** This writes a copy of the model that wears the livery. It needs Python and Pillow:

```bash
pip install pillow
python3 scripts/wear_livery.py lc-gt3.glb liveries/crest.webp crest.glb
```

**In Blender.** Pick the material `body_paint_primary` and change the picture behind Base Color.

**In three.js:**

```js
const colour = await textures.loadAsync("liveries/crest.webp");
const finish = await textures.loadAsync("liveries/crest_finish.webp");
colour.colorSpace = THREE.SRGBColorSpace;
colour.flipY = finish.flipY = false;
colour.anisotropy = 8;

car.traverse((part) => {
  const paint = part.material;
  if (paint?.name !== "body_paint_primary") return;
  paint.map = colour;
  paint.roughnessMap = paint.metalnessMap = paint.clearcoatMap = finish;
  paint.roughness = paint.metalness = paint.clearcoat = 1;
  paint.needsUpdate = true;
});
```

## The ten liveries

| No. | Livery | Picture |
| --: | :-- | :-- |
| 3 | LibreCorsa Factory | [`handover.webp`](../liveries/handover.webp) |
| 4 | LibreCorsa Crest | [`crest.webp`](../liveries/crest.webp) |
| 5 | LibreCorsa Echo | [`echo.webp`](../liveries/echo.webp) |
| 17 | Svalbrik Racing | [`svalbrik.webp`](../liveries/svalbrik.webp) |
| 24 | Alp Yalay | [`alp_green.webp`](../liveries/alp_green.webp) |
| 24 | Alp Yalay Dark | [`alp_dark.webp`](../liveries/alp_dark.webp) |
| 28 | Roscorvo GT | [`roscorvo.webp`](../liveries/roscorvo.webp) |
| 44 | Halvorn Endurance | [`halvorn.webp`](../liveries/halvorn.webp) |
| 62 | Keldberg GT | [`keldberg.webp`](../liveries/keldberg.webp) |
| 88 | Dornvek Carbon | [`dornvek_violet.webp`](../liveries/dornvek_violet.webp) |

Except for LibreCorsa and me, the teams, drivers and sponsors on them are invented.

They're drawn by code. To change one, edit its `livery_….py` in `scripts/lc_gt3_v3/` and run:

```bash
uv run --with skia-python --with fonttools --with brotli --with numpy --with scipy --with pillow \
  python scripts/build_lc_gt3_liveries.py --glb lc-gt3.glb --out mine --only crest
```

One livery takes about two minutes. `--preview front34,side,top` draws quick pictures of the car instead of the map.

## Show it to people

Post it on [Discord](https://discord.gg/hCZCvsksgH) or [r/librecorsa](https://www.reddit.com/r/librecorsa/). If you'd like to see it in the game, say so there.
