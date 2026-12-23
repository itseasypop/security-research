"""Bake everything the web view needs from Blender into site/assets/tree.bin.

  blender -b --python art/bake.py -- [--spp 2048] [--out site/assets/tree.bin]

The helix is symmetric under one leaf step (turn by STEP, drop by DROP), so every leaf sees the same surroundings. One
path-traced bake of one leaf is therefore correct for all of them, however many records there are. What is baked is
light transport rather than light: how much of each neighbour's glow reaches each vertex. The page multiplies it by the
colour each neighbour has in the current data.
"""
from __future__ import annotations

import argparse
import gzip
import json
import math
import struct
import sys
import tempfile
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene as S  # noqa: E402
import tree  # noqa: E402

GLYPHS = "0123456789-DEFGNRV"
GW, GH, SPREAD, CELL = 32, 48, 6.0, 0.6   # glyph tile in the distance-field atlas: pixels, spread, width in ems
ID_SIZE, ID_STEP = 0.064, 0.0300          # engraved text: size, distance between characters
LUT_N, LUT_LO, LUT_HI = 24, -10.0, 6.5  # log2 range covered by the tone curve
SAMPLE = "f4699dc37df6703db13df227291ebd01"  # any code will do: every one has the same digit sum


def groups():
    return [
        {(0,): 0, (-1,): 1, (1,): 2},
        {(-2, -3): 0, (2, 3): 1, tuple(range(-34, -29)): 2},
    ]


def target(name, me, m):
    white = S.material("White", lambda nt, out: nt.links.new(nt.nodes.new("ShaderNodeBsdfDiffuse").outputs[0], out.inputs["Surface"]))
    n = white.node_tree.nodes
    next(x for x in n if x.type == "BSDF_DIFFUSE").inputs["Color"].default_value = (1, 1, 1, 1)
    me.materials.clear()
    me.materials.append(white)
    me.color_attributes.new("bake", "FLOAT_COLOR", "POINT")
    me.color_attributes.active_color_index = 0
    return S.add(name, me, m=m)


def bake(objs, spp):
    s = bpy.context.scene
    s.cycles.samples = spp
    s.cycles.use_denoising = False
    s.cycles.use_adaptive_sampling = False
    s.cycles.sample_clamp_indirect = 0
    out = []
    for o in objs:
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, target="VERTEX_COLORS")
        a = np.empty(len(o.data.vertices) * 4, np.float32)
        o.data.color_attributes["bake"].data.foreach_get("color", a)
        out.append(a.reshape(-1, 4)[:, :3].copy())
    return out


def mesh_arrays(me):
    me.calc_loop_triangles()
    v = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", v)
    n = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("normal", n)
    t = np.empty(len(me.loop_triangles) * 3, np.int32)
    me.loop_triangles.foreach_get("vertices", t)
    return v.reshape(-1, 3), n.reshape(-1, 3), t


def render_pixels(w, h, path):
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.image_settings.file_format = "OPEN_EXR"
    s.render.image_settings.color_depth = "32"
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path)
    im.colorspace_settings.name = "Non-Color"
    a = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(a)
    bpy.data.images.remove(im)
    return a.reshape(h, w, 4)


def glyph_atlas(tmp):
    """Signed distance field of the characters used in record IDs."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.setup((64, 64), 16)
    s = bpy.context.scene
    s.cycles.use_denoising = False
    s.view_settings.view_transform = "Raw"
    s.view_settings.look = "None"
    ss = 6
    mat = S.material("w", S.emitter((1, 1, 1), 1.0))
    font = bpy.data.fonts.load(S.FONT)
    for k, ch in enumerate(GLYPHS):
        cu = bpy.data.curves.new(ch, "FONT")
        cu.body, cu.font, cu.size, cu.align_x, cu.align_y = ch, font, 1.0, "CENTER", "CENTER"
        cu.materials.append(mat)
        o = bpy.data.objects.new(ch, cu)
        o.location = ((k + 0.5) * CELL, 0, 0)
        s.collection.objects.link(o)
    cam = bpy.data.cameras.new("c")
    cam.type = "ORTHO"
    cam.ortho_scale = len(GLYPHS) * CELL
    co = bpy.data.objects.new("c", cam)
    co.location = (len(GLYPHS) / 2 * CELL, 0, 5)
    s.collection.objects.link(co)
    s.camera = co
    W, H = GW * len(GLYPHS), GH
    hi = render_pixels(W * ss, H * ss, str(Path(tmp) / "glyph.exr"))[..., 0] > 0.5
    sd = np.empty((H, W), np.float32)
    for k in range(len(GLYPHS)):
        g = hi[:, k * GW * ss:(k + 1) * GW * ss]
        pad = np.pad(g, 1)
        edge = np.argwhere((pad[1:-1, 1:-1]) & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])).astype(np.float32)
        yy, xx = np.mgrid[0:GH, 0:GW].astype(np.float32)
        p = np.stack([(yy + 0.5) * ss - 0.5, (xx + 0.5) * ss - 0.5], -1).reshape(-1, 1, 2)
        d = np.sqrt(((p - edge[None]) ** 2).sum(-1)).min(1).reshape(GH, GW) / ss
        ins = g[(yy * ss + ss // 2).astype(int), (xx * ss + ss // 2).astype(int)]
        sd[:, k * GW:(k + 1) * GW] = np.where(ins, d, -d)
    return np.clip(sd / SPREAD * 0.5 + 0.5, 0, 1)


def tone_lut(tmp):
    """Blender's own view transform sampled into a cube, so the page and the renders share one tone curve."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.setup((64, 64), 1)
    s = bpy.context.scene
    N = LUT_N
    ax = 2.0 ** (LUT_LO + (LUT_HI - LUT_LO) * np.arange(N) / (N - 1))
    ax[0] = 0.0
    b, g, r = np.meshgrid(ax, ax, ax, indexing="ij")
    px = np.stack([r, g, b, np.ones_like(r)], -1).reshape(N, N * N, 4).astype(np.float32)
    # rows are blue, columns are green*N + red
    im = bpy.data.images.new("lut", N * N, N, float_buffer=True, alpha=False)
    im.colorspace_settings.name = "Linear Rec.709"
    im.pixels.foreach_set(px.ravel())
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGB"
    s.render.image_settings.color_depth = "16"
    path = str(Path(tmp) / "lut.png")
    im.save_render(path, scene=s)
    q = bpy.data.images.load(path)
    q.colorspace_settings.name = "Non-Color"
    a = np.empty(N * N * N * 4, np.float32)
    q.pixels.foreach_get(a)
    return a.reshape(N, N, N, 4)[..., :3]


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--spp", type=int, default=2048)
    ap.add_argument("--out", default=str(S.ROOT / "site" / "assets" / "tree.bin"))
    a = ap.parse_args(argv)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.setup((64, 64), 64)
    cap, ball, plate = S.cap_mesh(loops=True), S.ball_mesh(), S.plate_mesh()
    ball.transform(Matrix.Scale(S.NODE_R, 4))
    rail = S.rail_mesh(0, 1, per_leaf=8, sides=12)
    plate.materials.append(S.material("Glass", S.glass))
    metal = S.material("Brass", S.brass)
    c2, b2 = S.cap_mesh(), S.ball_mesh()
    c2.materials.append(metal)
    b2.materials.append(metal)
    for i in range(-40, 41):
        m = S.leaf_matrix(i)
        S.add(f"plate_{i}", plate, m=m)
        if i:
            S.add(f"cap_{i}", c2, m=m)
            S.add(f"node_{i}", b2, m=m @ Matrix.Scale(S.NODE_R, 4))
    S.add("rail_a", S.rail_mesh(-40, 0), metal)
    S.add("rail_b", S.rail_mesh(1, 40), metal)
    m0 = S.leaf_matrix(0)
    objs = [target("t_cap", cap, m0), target("t_node", ball, m0), target("t_rail", rail, Matrix.Identity(4))]

    fil = S.filament_mesh(SAMPLE, "lit")
    passes = []
    for g in groups():
        lit = []
        for idx, ch in g.items():
            rgb = [0.0, 0.0, 0.0]
            rgb[ch] = 1.0
            mat = S.material(f"e{ch}", S.emitter(rgb, S.LIT, graded=True))
            for i in idx:
                me = fil.copy()
                me.materials.append(mat)
                lit.append(S.add(f"fil_{i}", me, m=S.leaf_matrix(i)))
        passes.append(bake(objs, a.spp))
        for o in lit:
            bpy.data.objects.remove(o)
        print("baked", [tuple(np.round(p.max(0), 4)) for p in passes[-1]])
    w = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND")
    w.inputs["Color"].default_value = (1, 1, 1, 1)
    sky = bake(objs, a.spp // 2)
    print("sky", [tuple(np.round((p.min(0)[0], p.max(0)[0]), 3)) for p in sky])

    geo, trans = {}, {}
    rail.transform(m0.inverted())       # every mesh in the page is relative to its leaf
    for k, o in zip(("cap", "node", "rail"), objs):
        geo[k] = mesh_arrays(o.data)
    geo["plate"] = mesh_arrays(plate)
    for j, k in enumerate(("cap", "node", "rail")):
        trans[k] = np.concatenate([passes[0][j], passes[1][j], sky[j][:, :1]], 1)
    with tempfile.TemporaryDirectory() as tmp:
        atlas = glyph_atlas(tmp)
        lut = tone_lut(tmp)

    top = max(float(t[:, :6].max()) for t in trans.values())
    head = {"v": 1, "perTurn": S.PER_TURN, "radius": S.RADIUS, "drop": S.DROP, "treeSize": tree.TREE_SIZE,
            "plate": [S.PLATE_W, S.PLATE_H, S.PLATE_D, S.PLATE_TOP], "cap": [S.CAP_W, S.CAP_H, S.CAP_D, S.CAP_TOP],
            "fil": [S.FIL_W, S.FIL_TOP, S.FIL_H, S.FIL_R, S.BEAD_R], "node": S.NODE_R, "root": S.ROOT_R,
            "rgb": S.TYPE_RGB, "wait": S.WAIT_RGB, "fail": S.FAIL_RGB, "emit": [S.LIT, S.BEAD, S.WAIT, S.FAIL], "grad": S.GRAD,
            "lights": [x[1:] for x in S.LIGHTS],
            "glyphs": GLYPHS, "glyph": [GW, GH, SPREAD, CELL], "text": [ID_SIZE, ID_STEP], "lut": [LUT_N, LUT_LO, LUT_HI], "transportMax": top, "mesh": {}}
    blob = bytearray()

    def put(arr):
        while len(blob) % 4:
            blob.append(0)
        at = len(blob)
        blob.extend(arr.tobytes())
        return at
    for k, (v, n, t) in geo.items():
        q = np.round(np.clip(n, -1, 1) * 127).astype(np.int8)
        rec = {"n": len(v), "i": len(t), "pos": put(v.astype("<f4")), "nor": put(np.concatenate([q, np.zeros((len(q), 1), np.int8)], 1)), "idx": put(t.astype("<u2"))}
        if k in trans:
            x = trans[k].copy()
            x[:, :6] = np.sqrt(np.clip(x[:, :6] / top, 0, 1))   # square root keeps precision in the dim end
            x = np.concatenate([x, np.zeros((len(x), 1), np.float32)], 1)
            rec["tr"] = put(np.round(np.clip(x, 0, 1) * 255).astype(np.uint8))
        head["mesh"][k] = rec
        print(k, rec["n"], "verts", rec["i"] // 3, "tris")
    head["atlas"] = put(np.round(atlas * 255).astype(np.uint8))
    head["lutAt"] = put(np.round(np.clip(lut, 0, 1) * 255).astype(np.uint8))
    h = json.dumps(head, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    raw = struct.pack("<I", len(h)) + h + bytes(blob)
    out = Path(a.out).resolve()
    out.write_bytes(gzip.compress(raw, 9, mtime=0))
    print("wrote", out, len(raw), "->", out.stat().st_size)


if __name__ == "__main__":
    main()
