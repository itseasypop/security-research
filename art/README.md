# The record tree

The home page shows one glass plate per research record, hung in submission order from a brass helix. This folder holds
the Blender side of it. Nothing here runs in CI: the results are committed under [`site/assets/`](../site/assets/).

| File | What it does | Writes |
|---|---|---|
| [`scene.py`](scene.py) | Builds the scene from `data/research.json` and renders stills with Cycles | PNGs, by hand to the `.webp` and `.jpg` files below |
| [`bake.py`](bake.py) | Bakes geometry, light transport, the engraving font and the AgX tone curve | `site/assets/tree.bin` |
| [`../scripts/tree.py`](../scripts/tree.py) | Encodes each record ID into 32 digits that add up to 240 | used by both, and by the site build |
| [`../site/assets/tree.js`](../site/assets/tree.js) | Draws the tree live with WebGL2, from `tree.bin` and the current data | |

New records and changed outcomes need no rendering. The site build writes `tree.json` from the synchronized data, and the
page lights the plates from that. Every plate sees the same surroundings, because the helix looks the same from each step,
so one baked plate is correct for all of them.

To rebuild after changing the scene (Blender 5.3, any GPU that Cycles supports):

```sh
blender -b --factory-startup --python art/bake.py -- --spp 2048
blender -b --factory-startup --python art/scene.py -- --out renders --shots hero --res 1920x1120 --spp 256
blender -b --factory-startup --python art/scene.py -- --out renders --shots plate --res 1600x1200 --spp 256
blender -b --factory-startup --python art/scene.py -- --out renders --shots og --res 1200x630 --spp 256
# lift black to the page background (#0b0c0e), then compress: hero -> tree.webp, plate -> plate.webp
ffmpeg -i renders/hero.png -vf "lutrgb=r='255-(255-val)*244/255':g='255-(255-val)*243/255':b='255-(255-val)*241/255'" -c:v libwebp -quality 80 site/assets/tree.webp
```

`og.jpg`, the preview shown when the site is shared, is the `og` render with the name and tagline set on top. The numbered
pointers on `plate.webp` are drawn by the page (`PLATE_MARKS` in `scripts/build_site.py`) and must move if that camera does.

The IDs are engraved with DejaVu Sans Mono, which ships with Blender. AgX is by Troy Sobotka.
