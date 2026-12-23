"""Blender scene for the record tree: a brass rail wound into a helix, with one glass plate per record.

  blender -b --python art/scene.py -- --out DIR [--shots hero,...] [--res 1600x1000] [--spp 256] [--save tree.blend]

Geometry follows scripts/tree.py: the rail is the tree's chain of internal nodes, each bead is one node, each plate is
the one-time key hanging off it, and the 32 filaments in a plate are that key's hash chains. A filament glows from the
digit the encoding picked up to the top of the chain, so every plate has the same length of lit thread. Only plates
whose record was confirmed on shrincs.review are lit.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import tree  # noqa: E402

# ---------------------------------------------------------------- dimensions (also used by the web view)
PER_TURN = 32                       # 256 leaves are exactly eight turns
STEP = 2 * math.pi / PER_TURN
RADIUS = 3.0
PITCH = 2.15                        # drop per turn
DROP = PITCH / PER_TURN
PLATE_W, PLATE_H, PLATE_D = 0.50, 1.25, 0.045
CAP_W, CAP_H, CAP_D = 0.50, 0.10, 0.075
CAP_TOP = -0.085                    # below the rail
PLATE_TOP = CAP_TOP - CAP_H + 0.012
FIL_W, FIL_TOP, FIL_H = 0.424, PLATE_TOP - 0.075, 1.10
FIL_R, BEAD_R = 0.0024, 0.0054
RAIL_R, NODE_R, ROOT_R = 0.026, 0.052, 0.125
FONT = str(Path(bpy.utils.resource_path("LOCAL")) / "datafiles" / "fonts" / "DejaVuSansMono.woff2")
BLANKS = 72                         # unused keys drawn after the last record

TYPE_RGB = {"finding": (0.035, 0.22, 1.0), "review": (1.0, 0.17, 0.012), "null-result": (0.0, 0.52, 0.33)}
WAIT_RGB = (1.0, 0.36, 0.03)
FAIL_RGB = (1.0, 0.015, 0.012)
NEUTRAL_RGB = (0.3, 0.34, 0.42)
LIT, BEAD, WAIT, FAIL = 4.2, 15.0, 3.2, 7.0     # emission strengths
GRAD = (0.34, 0.9, 4.5)             # along a chain, light is GRAD[0] + GRAD[1] * exp(-GRAD[2] * height above the bead)
LIGHTS = [  # softboxes: name, degrees round from the camera, distance, height, width, height, watts, colour
    ("Front", 8, 22, 7, 16, 9, 1500, (1.0, 0.93, 0.84)),
    ("Key", 58, 13, 5, 1.6, 12, 620, (0.82, 0.91, 1.0)),
    ("Edge", -52, 13, 2, 0.9, 12, 420, (1.0, 0.86, 0.68)),
    ("Rim", -138, 12, 4, 2, 12, 900, (1.0, 0.80, 0.58)),
    ("Top", 150, 8, 12, 9, 4, 420, (0.72, 0.84, 1.0)),
]


def leaf_matrix(i: float) -> Matrix:
    a = i * STEP
    # local +Y is radially outward, +Z up, +X along the rail
    return Matrix.Translation((RADIUS * math.cos(a), RADIUS * math.sin(a), -i * DROP)) @ Matrix.Rotation(a - math.pi / 2, 4, "Z")


# ---------------------------------------------------------------- mesh helpers
def new_mesh(name: str, bm: bmesh.types.BMesh, smooth=True) -> bpy.types.Mesh:
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
    return me


def box(bm, sx, sy, sz, cz, bevel=0.0, seg=3, corner=0.0):
    r = bmesh.ops.create_cube(bm, size=1.0)
    vs = r["verts"]
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=vs)
    bmesh.ops.translate(bm, vec=(0, 0, cz), verts=vs)
    if corner:
        es = [e for v in vs for e in v.link_edges if abs((e.verts[0].co - e.verts[1].co).normalized().y) > 0.99]
        es = list({e for e in es})
        r = bmesh.ops.bevel(bm, geom=es, offset=corner, segments=5, profile=0.5, affect="EDGES")
    if bevel:
        es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(60) and all(abs(v.co.z - cz) <= sz / 2 + 1e-5 and abs(v.co.x) <= sx / 2 + 1e-5 for v in e.verts)]
        bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=seg, profile=0.5, affect="EDGES")


def tube_along(points, frames, r, sides=12) -> bmesh.types.BMesh:
    bm = bmesh.new()
    rings = []
    for p, (u, v) in zip(points, frames):
        rings.append([bm.verts.new(p + r * (math.cos(t) * u + math.sin(t) * v)) for t in (2 * math.pi * k / sides for k in range(sides))])
    for a, b in zip(rings, rings[1:]):
        for k in range(sides):
            bm.faces.new((a[k], a[(k + 1) % sides], b[(k + 1) % sides], b[k]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    return bm


def cut(bm, axis: int, at: list[float]):
    """Extra edge loops, so lighting baked to vertices has somewhere to land."""
    for v in at:
        co, no = [0.0] * 3, [0.0] * 3
        co[axis], no[axis] = v, 1.0
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=co, plane_no=no)


def rail_mesh(i0: float, i1: float, per_leaf=4, sides=14) -> bpy.types.Mesh:
    pts, frs = [], []
    n = int(round((i1 - i0) * per_leaf))
    for k in range(n + 1):
        i = i0 + (i1 - i0) * k / n
        a = i * STEP
        er = Vector((math.cos(a), math.sin(a), 0))
        t = Vector((-math.sin(a) * RADIUS * STEP, math.cos(a) * RADIUS * STEP, -DROP)).normalized()
        pts.append(er * RADIUS + Vector((0, 0, -i * DROP)))
        frs.append((er, t.cross(er)))
    return new_mesh("rail", tube_along(pts, frs, RAIL_R, sides))


def cap_mesh(loops=False) -> bpy.types.Mesh:
    bm = bmesh.new()
    box(bm, CAP_W, CAP_D, CAP_H, CAP_TOP - CAP_H / 2, bevel=0.011, seg=3)
    if loops:
        cut(bm, 0, [CAP_W * (k / 12 - 0.5) for k in range(1, 12)])
        cut(bm, 1, [-0.012, 0.012])
        cut(bm, 2, [CAP_TOP - CAP_H * k for k in (0.3, 0.5, 0.7)])
    pin = bmesh.new()
    r = bmesh.ops.create_cone(pin, cap_ends=False, segments=12, radius1=0.016, radius2=0.016, depth=-CAP_TOP + 0.02)
    bmesh.ops.translate(pin, vec=(0, 0, CAP_TOP / 2), verts=r["verts"])
    if loops:
        cut(pin, 2, [CAP_TOP * k for k in (0.25, 0.5, 0.75)])
    tmp = bpy.data.meshes.new("pin")
    pin.to_mesh(tmp)
    pin.free()
    bm.from_mesh(tmp)
    bpy.data.meshes.remove(tmp)
    return new_mesh("cap", bm)


def ball_mesh() -> bpy.types.Mesh:
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1)
    return new_mesh("node", bm)


def plate_mesh() -> bpy.types.Mesh:
    bm = bmesh.new()
    box(bm, PLATE_W, PLATE_D, PLATE_H, PLATE_TOP - PLATE_H / 2, bevel=0.008, seg=3, corner=0.03)
    return new_mesh("plate", bm)


def engraving(text: str) -> bpy.types.Mesh:
    """The record ID, filled into the front of the cap."""
    font = next((f for f in bpy.data.fonts if f.name.startswith("DejaVu")), None) or bpy.data.fonts.load(FONT)
    cu = bpy.data.curves.new("id", "FONT")
    cu.body, cu.font, cu.size = text, font, 0.064
    cu.align_x, cu.align_y = "CENTER", "CENTER"
    cu.space_character = 1.08
    o = bpy.data.objects.new("tmp", cu)
    bpy.context.scene.collection.objects.link(o)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    bpy.data.curves.remove(cu)
    # stand it up on the outward face: text X runs along -X so it reads correctly from outside
    me.transform(Matrix.Translation((0, CAP_D / 2 + 0.0006, CAP_TOP - CAP_H / 2)) @ Matrix.Rotation(math.pi, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "X"))
    return me


def filament_mesh(digits: str, part: str) -> bpy.types.Mesh:
    """part: 'lit' (digit to tip), 'dark' (start of chain to digit) or 'bead' (the revealed value)."""
    bm = bmesh.new()
    start = bm.verts.layers.float.new("start")
    for c, ch in enumerate(digits):
        d = int(ch, 16)
        x = ((tree.CHAINS - 1) / 2 - c) * FIL_W / (tree.CHAINS - 1)
        z = FIL_TOP - FIL_H + FIL_H * d / tree.DIGIT_MAX
        if part == "bead":
            r = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=BEAD_R)
            bmesh.ops.translate(bm, vec=(x, 0, z), verts=r["verts"])
            continue
        z0, z1, rad = (z, FIL_TOP + 0.05, FIL_R) if part == "lit" else (FIL_TOP - FIL_H, z, FIL_R * 0.45)
        if z1 - z0 < 1e-4:
            continue
        r = bmesh.ops.create_cone(bm, cap_ends=False, segments=6, radius1=rad, radius2=rad, depth=z1 - z0)
        bmesh.ops.translate(bm, vec=(x, 0, (z0 + z1) / 2), verts=r["verts"])
        for v in r["verts"]:
            v[start] = z
    return new_mesh(f"fil_{part}", bm)


# ---------------------------------------------------------------- materials
def material(name, build):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    build(nt, out)
    return m


def brass(nt, out):
    n, l = nt.nodes, nt.links
    p = n.new("ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = (0.78, 0.60, 0.36, 1)
    p.inputs["Metallic"].default_value = 1.0
    p.inputs["Roughness"].default_value = 0.24
    tc = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (3, 140, 140)
    ns = n.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value = 1.0
    ns.inputs["Detail"].default_value = 3.0
    rg = n.new("ShaderNodeMapRange")
    rg.inputs["To Min"].default_value, rg.inputs["To Max"].default_value = 0.17, 0.34
    l.new(tc.outputs["Object"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], ns.inputs["Vector"])
    l.new(ns.outputs[0], rg.inputs["Value"])
    l.new(rg.outputs["Result"], p.inputs["Roughness"])
    l.new(p.outputs[0], out.inputs["Surface"])


def glass(nt, out):
    n, l = nt.nodes, nt.links
    g = n.new("ShaderNodeBsdfPrincipled")
    g.inputs["Base Color"].default_value = (0.86, 0.92, 0.94, 1)
    g.inputs["Transmission Weight"].default_value = 1.0
    g.inputs["Roughness"].default_value = 0.025
    g.inputs["IOR"].default_value = 1.46
    # Let the filaments light their surroundings: glass is clear to shadow and diffuse rays.
    t = n.new("ShaderNodeBsdfTransparent")
    t.inputs["Color"].default_value = (0.9, 0.94, 0.95, 1)
    lp = n.new("ShaderNodeLightPath")
    mx = n.new("ShaderNodeMath")
    mx.operation = "MAXIMUM"
    l.new(lp.outputs["Is Shadow Ray"], mx.inputs[0])
    l.new(lp.outputs["Is Diffuse Ray"], mx.inputs[1])
    mix = n.new("ShaderNodeMixShader")
    l.new(mx.outputs[0], mix.inputs[0])
    l.new(g.outputs[0], mix.inputs[1])
    l.new(t.outputs[0], mix.inputs[2])
    l.new(mix.outputs[0], out.inputs["Surface"])


def enamel(nt, out):
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = (0.012, 0.011, 0.010, 1)
    p.inputs["Roughness"].default_value = 0.4
    nt.links.new(p.outputs[0], out.inputs["Surface"])


def emitter(rgb, strength, graded=False):
    def build(nt, out):
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*rgb, 1)
        em.inputs["Strength"].default_value = strength
        if graded:
            def math_node(op, a, b):
                m = nt.nodes.new("ShaderNodeMath")
                m.operation = op
                for k, v in enumerate((a, b)):
                    if isinstance(v, (int, float)):
                        m.inputs[k].default_value = v
                    elif v is not None:
                        nt.links.new(v, m.inputs[k])
                return m.outputs[0]
            at = nt.nodes.new("ShaderNodeAttribute")
            at.attribute_name = "start"
            xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], xyz.inputs[0])
            y = math_node("SUBTRACT", xyz.outputs["Z"], at.outputs["Fac"])
            g = math_node("ADD", GRAD[0], math_node("MULTIPLY", GRAD[1], math_node("EXPONENT", math_node("MULTIPLY", y, -GRAD[2]), None)))
            nt.links.new(math_node("MULTIPLY", g, strength), em.inputs["Strength"])
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    return build


def wire(nt, out):
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = (0.35, 0.36, 0.38, 1)
    p.inputs["Metallic"].default_value = 0.6
    p.inputs["Roughness"].default_value = 0.35
    nt.links.new(p.outputs[0], out.inputs["Surface"])


# ---------------------------------------------------------------- scene
def add(name, me, mat=None, m=None, coll=None):
    o = bpy.data.objects.new(name, me)
    if m is not None:
        o.matrix_world = m
    if mat is not None and not me.materials:
        me.materials.append(mat)
    (coll or bpy.context.scene.collection).objects.link(o)
    return o


def area_light(name, loc, target, size, power, rgb):
    d = bpy.data.lights.new(name, "AREA")
    d.shape = "RECTANGLE"
    d.size, d.size_y = size
    d.energy = power
    d.color = rgb
    o = bpy.data.objects.new(name, d)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o)
    return o


def build(leaves: list[dict], lo: int, hi: int):
    """Leaves lo..hi (hi may run past the last record into unused keys)."""
    mats = {
        "brass": material("Brass", brass), "glass": material("Glass", glass), "wire": material("Chain", wire), "enamel": material("Enamel", enamel),
        "wait": material("Waiting", emitter(WAIT_RGB, WAIT)), "fail": material("Not upheld", emitter(FAIL_RGB, FAIL)),
        "neutral": material("Neutral", emitter(NEUTRAL_RGB, WAIT)),
        **{t: material(f"Lit {t}", emitter(c, LIT, graded=True)) for t, c in TYPE_RGB.items()},
        **{t + "+": material(f"Bead {t}", emitter(tuple(0.12 + 0.88 * x for x in c), BEAD)) for t, c in TYPE_RGB.items()},
    }
    colls = {k: bpy.data.collections.new(k) for k in ("Rail", "Plates", "Chains")}
    for c in colls.values():
        bpy.context.scene.collection.children.link(c)
    cap, plate = cap_mesh(), plate_mesh()
    cap.materials.append(mats["brass"])
    plate.materials.append(mats["glass"])
    ball = ball_mesh()
    ball.materials.append(mats["brass"])
    T = tree.TREE_SIZE
    for k in range(lo // T, hi // T + 1):
        a, b = max(lo, k * T), min(hi, (k + 1) * T - 1)
        if b > a:
            add(f"rail_{k}", rail_mesh(a if a > lo else lo, b), mats["brass"], coll=colls["Rail"])
    for i in range(lo, hi + 1):
        m = leaf_matrix(i)
        r = ROOT_R if i % T == 0 else NODE_R
        add(f"node_{i}", ball, m=m @ Matrix.Scale(r, 4), coll=colls["Rail"])
        add(f"cap_{i}", cap, m=m, coll=colls["Rail"])
        add(f"plate_{i}", plate, m=m, coll=colls["Plates"])
        if i >= len(leaves):
            continue
        leaf = leaves[i]
        st = leaf["state"]
        add(f"id_{i}", engraving(leaf["id"]), mats["enamel"], m, colls["Rail"])
        add(f"dark_{i}", filament_mesh(leaf["digits"], "dark"), mats["wire"], m, colls["Chains"])
        if st == "confirmed":
            add(f"lit_{i}", filament_mesh(leaf["digits"], "lit"), mats[leaf["type"]], m, colls["Chains"])
            add(f"bead_{i}", filament_mesh(leaf["digits"], "bead"), mats[leaf["type"] + "+"], m, colls["Chains"])
        else:
            add(f"dark2_{i}", filament_mesh(leaf["digits"], "lit"), mats["wire"], m, colls["Chains"])
            add(f"bead_{i}", filament_mesh(leaf["digits"], "bead"), mats[{"waiting": "wait", "not-upheld": "fail"}.get(st, "neutral")], m, colls["Chains"])
    return mats


SHOTS = {
    # The view turns with the helix: leaf `leaf` always faces the camera. Eye and target are relative to its place on the
    # axis, `zoom` is the focal length in picture heights, `shift` moves the centre of the picture (1 = half a width).
    "hero": dict(leaf=236, eye=(10.5, 0, 4.6), at=(0, 0, -0.9), roll=6, zoom=1.35, shift=(0.44, 0.02), focus=(3, 0, -0.7), aperture=0.13),
    "macro": dict(leaf=228, eye=(6.25, 0.35, -0.35), at=(3, 0, -0.74), roll=2.5, zoom=1.42, shift=(0.36, 0.02), focus=(3.02, 0, -0.75), aperture=0.05),
    # stills for the page
    "plate": dict(leaf=228.6, eye=(5.75, -0.62, -0.18), at=(3, 0.0, -0.76), roll=3, zoom=1.42, shift=(0, 0), focus=(3.02, 0, -0.75), aperture=0.05),
    "og": dict(leaf=236, eye=(10.5, 0, 4.6), at=(0, 0, -0.9), roll=6, zoom=1.6, shift=(0.46, 0.0), focus=(3, 0, -0.7), aperture=0.13),
}


def camera(shot: dict):
    c = bpy.data.cameras.get("Camera") or bpy.data.cameras.new("Camera")
    o = bpy.data.objects.get("Camera")
    if not o:
        o = bpy.data.objects.new("Camera", c)
        bpy.context.scene.collection.objects.link(o)
    a, z = shot["leaf"] * STEP, -shot["leaf"] * DROP
    turn = Matrix.Translation((0, 0, z)) @ Matrix.Rotation(a, 4, "Z")
    eye, at = Vector(shot["eye"]), Vector(shot["at"])
    fw = (at - eye).normalized()
    o.matrix_world = turn @ Matrix.Translation(eye) @ fw.to_track_quat("-Z", "Y").to_matrix().to_4x4() @ Matrix.Rotation(math.radians(shot["roll"]), 4, "Z")
    r = bpy.context.scene.render
    w, h = r.resolution_x, r.resolution_y
    c.sensor_fit, c.sensor_width = "HORIZONTAL", 36
    c.lens = shot["zoom"] * h / w * 36
    c.shift_x, c.shift_y = -shot["shift"][0] / 2, -shot["shift"][1] / 2 * h / w
    c.clip_start, c.clip_end = 0.05, 200
    c.dof.use_dof = True
    c.dof.focus_distance = (Vector(shot["focus"]) - eye).dot(fw)
    c.dof.aperture_fstop = c.lens / 1000 / (2 * shot["aperture"])
    c.dof.aperture_blades = 0
    bpy.context.scene.camera = o
    return a, z


def lights(a: float, z: float):
    """Studio lights, placed relative to the camera's azimuth."""
    for o in [o for o in bpy.data.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(o)

    for name, az, r, h, sx, sy, power, rgb in LIGHTS:
        b = a + math.radians(az)
        area_light(name, (r * math.cos(b), r * math.sin(b), z + h), (0, 0, z), (sx, sy), power, rgb)


def setup(res, spp):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    p = bpy.context.preferences.addons["cycles"].preferences
    p.compute_device_type = "OPTIX"
    p.get_devices()
    for d in p.devices:
        d.use = d.type == "OPTIX"
    cy = s.cycles
    cy.device = "GPU"
    cy.samples = spp
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.012
    cy.use_denoising = True
    cy.denoiser = "OPENIMAGEDENOISE"
    cy.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    try:
        cy.denoising_use_gpu = True
    except Exception:
        pass
    cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces = 14, 3, 5
    cy.transmission_bounces, cy.transparent_max_bounces = 12, 24
    cy.caustics_reflective = cy.caustics_refractive = False
    cy.sample_clamp_indirect = 6.0
    s.render.resolution_x, s.render.resolution_y = res
    s.render.resolution_percentage = 100
    s.render.film_transparent = False
    s.render.use_persistent_data = True
    w = bpy.data.worlds.new("World")
    s.world = w
    try:
        w.use_nodes = True
    except Exception:
        pass
    bg = next((n for n in w.node_tree.nodes if n.type == "BACKGROUND"), None)
    if bg is None:
        bg = w.node_tree.nodes.new("ShaderNodeBackground")
        ow = next((n for n in w.node_tree.nodes if n.type == "OUTPUT_WORLD"), None) or w.node_tree.nodes.new("ShaderNodeOutputWorld")
        w.node_tree.links.new(bg.outputs[0], ow.inputs["Surface"])
    bg.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1)
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.view_settings.exposure = 0.0


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--shots", default="hero")
    ap.add_argument("--res", default="960x600")
    ap.add_argument("--spp", type=int, default=64)
    ap.add_argument("--span", type=int, default=128, help="leaves built either side of the focus")
    ap.add_argument("--save")
    a = ap.parse_args(argv)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    setup(tuple(int(x) for x in a.res.split("x")), a.spp)
    leaves = tree.leaves(json.loads((ROOT / "data" / "research.json").read_text(encoding="utf-8"))["records"])
    names = a.shots.split(",")
    f0, f1 = min(SHOTS[n]["leaf"] for n in names), max(SHOTS[n]["leaf"] for n in names)
    build(leaves, max(0, int(f0) - a.span), min(len(leaves) - 1 + BLANKS, int(f1) + a.span))
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    s = bpy.context.scene
    for n in names:
        az, z = camera(SHOTS[n])
        lights(az, z)
        s.render.image_settings.file_format = "PNG"
        s.render.filepath = str(out / f"{n}.png")
        bpy.ops.render.render(write_still=True)
        print("rendered", n)
    if a.save:
        bpy.ops.wm.save_as_mainfile(filepath=a.save, compress=True)


if __name__ == "__main__":
    main()
