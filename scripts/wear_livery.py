"""
Puts a livery on the car: writes a copy of the model file that wears it.

  python3 scripts/wear_livery.py lc-gt3.glb liveries/crest.webp crest.glb

Needs Pillow. The picture of the finish is taken from the file beside it (crest_finish.webp); without one the paint is
plain gloss. Works on both files of the release, and on a file that already wears another livery.
"""
import io
import json
import os
import struct
import sys

from PIL import Image

PAINT, COLOUR, FINISH = "body_paint_primary", "lc_paint_colour", "lc_paint_finish"


def png(path):
    out = io.BytesIO()
    Image.open(path).convert("RGB").save(out, "PNG", optimize=True)
    return out.getvalue()


def put(g, blob, name, data):
    """Swaps the picture called `name`, or adds it, and returns the file's bytes and the picture's texture"""
    pad = data + bytes(-len(data) % 4)
    at = next((i for i, im in enumerate(g["images"]) if im.get("name") == name), None)
    if at is None:
        g["images"].append({"name": name, "mimeType": "image/png", "bufferView": len(g["bufferViews"])})
        g["bufferViews"].append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(data)})
        g["textures"].append({"source": len(g["images"]) - 1, "sampler": 0})
        blob = blob + pad
    else:
        view = g["bufferViews"][g["images"][at]["bufferView"]]
        start, stop = view.get("byteOffset", 0), view.get("byteOffset", 0) + (view["byteLength"] + 3) // 4 * 4
        blob = blob[:start] + pad + blob[stop:]
        for v in g["bufferViews"]:                     # (packed files keep their places in the extension)
            for place in (v, v.get("extensions", {}).get("EXT_meshopt_compression", {})):
                if place.get("buffer") == 0 and place.get("byteOffset", 0) > start:
                    place["byteOffset"] += len(pad) - (stop - start)
        view["byteLength"] = len(data)
        g["images"][at]["mimeType"] = "image/png"
    g["buffers"][0]["byteLength"] = len(blob)
    picture = at if at is not None else len(g["images"]) - 1
    return blob, next(i for i, t in enumerate(g["textures"]) if t.get("source") == picture)


def main():
    source, livery, target = sys.argv[1:4]
    with open(source, "rb") as f:
        head, size = f.read(12), struct.unpack("<II", f.read(8))[0]
        g, blob = json.loads(f.read(size)), f.read()[8:]
    finish = "{}_finish{}".format(*os.path.splitext(livery))
    material = next(m for m in g["materials"] if m["name"] == PAINT)
    look, coat = material["pbrMetallicRoughness"], material["extensions"]["KHR_materials_clearcoat"]
    blob, look["baseColorTexture"]["index"] = put(g, blob, COLOUR, png(livery))
    if os.path.exists(finish):
        # lacquer in red, roughness in green, metal in blue: just where glTF looks for them
        blob, texture = put(g, blob, FINISH, png(finish))
        look["metallicRoughnessTexture"], coat["clearcoatTexture"] = {"index": texture}, {"index": texture}
        look["metallicFactor"], look["roughnessFactor"], coat["clearcoatFactor"] = 1, 1, 1
    else:
        look.pop("metallicRoughnessTexture", None)
        coat.pop("clearcoatTexture", None)
        look["metallicFactor"], look["roughnessFactor"], coat["clearcoatFactor"] = 0, 0.3, 1
    text = json.dumps(g, separators=(",", ":"), ensure_ascii=False).encode()
    text += b" " * (-len(text) % 4)
    with open(target, "wb") as f:
        f.write(head[:8] + struct.pack("<III", 28 + len(text) + len(blob), len(text), 0x4E4F534A) + text + struct.pack("<II", len(blob), 0x004E4942) + blob)
    print(target, round(os.path.getsize(target) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
