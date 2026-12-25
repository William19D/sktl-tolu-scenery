"""Leaf pictures of the own trees of SKTL, modelled leaf by leaf and rendered from the front. No photograph is used: the colours were read on the video of
February 2024 and on Street View of April 2014 (research/evidence.md).   Blender -b --factory-startup -P tolu/tools/leaf_atlas.py -- OUT_FOLDER [Mango|Arboles|Setos]
Sheets of 4 cells a side: SKTL_Mango.png and SKTL_Arboles.png (1.5 m a cell) and SKTL_Setos.png (0.75 m a cell, two rows)."""
import math
import os
import sys

import bpy
import numpy as np

OUT = sys.argv[sys.argv.index("--") + 1]
WANT = sys.argv[sys.argv.index("--") + 2:] or ["Mango", "Arboles", "Setos"]
CELL, PX = 1.5, 512
R = np.random.default_rng(7)
lin = lambda c: np.where((c := np.asarray(c, float) / 255) <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
unit = lambda v: v / max(np.linalg.norm(v), 1e-9)


class Sheet:
    def __init__(s):
        s.v, s.f, s.c, s.k, s.full = [], [], [], [], False
        s.o = None

    def inside(s, pts):
        """A leaf that would cross the border of its cell is left out."""
        return s.o is None or np.abs(np.asarray(pts)[:, :2] - s.o).max() < CELL * (.5 if s.full else .485)

    def leaf(s, p, d, L, W, droop, colour, wide=.42, roll=0., back=False):
        """Blade folded along its rib. wide: where along the blade it is widest."""
        n = 6
        d = unit(d)
        t = np.linspace(0, 1, n + 1)
        rib = p + np.outer(t * L, d) + np.outer(t ** 2 * L * droop, (0, -1, 0))
        if not s.inside(rib + np.sign(rib - np.append(s.o if s.o is not None else (0, 0), 0)) * W / 2):
            return
        q = np.gradient(rib, axis=0)
        q /= np.linalg.norm(q, axis=1)[:, None]
        side = np.cross(q, (math.sin(roll), .15, math.cos(roll)))
        side /= np.maximum(np.linalg.norm(side, axis=1), 1e-6)[:, None]
        up = np.cross(side, q)
        w = W / 2 * np.where(t < wide, np.sin(t / wide * math.pi / 2) ** .8, np.cos((t - wide) / (1 - wide) * math.pi / 2) ** .9)
        i0 = len(s.v)
        for a in range(n + 1):
            for e in (-1, 0, 1):
                s.v.append(rib[a] + side[a] * w[a] * e + up[a] * w[a] * .35 * abs(e))
                s.c.append(colour)
                s.k.append((abs(e), t[a], 1., 1.))
        for a in range(n):
            for e in (0, 1):
                j = i0 + a * 3 + e
                s.f.append((j, j + 1, j + 4, j + 3))

    def twig(s, a, b, r, colour):
        a, b = np.asarray(a, float), np.asarray(b, float)
        d = unit(b - a)
        x = unit(np.cross(d, (0, 0, 1.)))
        y = np.cross(d, x)
        i0 = len(s.v)
        for p, k in ((a, 1.), (b, .6)):
            for g in range(5):
                h = g * math.tau / 5
                s.v.append(p + (x * math.cos(h) + y * math.sin(h)) * r * k)
                s.c.append(colour)
                s.k.append((1, 0, 0, 1.))
        for g in range(5):
            s.f.append((i0 + g, i0 + (g + 1) % 5, i0 + 5 + (g + 1) % 5, i0 + 5 + g))


def tone(rgb, spread=.16):
    c = lin(rgb) * (1 + R.normal(0, spread))
    return np.clip(c * (1 + R.normal(0, .05, 3)), 0, 1)


def discs(n, radius, gap):
    p = []
    for _ in range(6000):
        q = R.uniform(-radius, radius, 2)
        if np.hypot(*q) < radius and all(np.hypot(*(q - o)) > gap for o in p):
            p.append(q)
        if len(p) == n:
            break
    return p


def rosettes(s, o, n, radius, colours, size=(.19, .27), width=.052, count=(9, 15), hang=.45, dome=.32, gap=.17, young=0., panicle=0., wood=(70, 62, 50)):
    """Ends of mango branches: long narrow leaves round each tip, hanging."""
    s.o, s.full = np.array(o), dome < .1
    for q in discs(n, radius, gap):
        k = 1 - (np.hypot(*q) / radius) ** 2
        c = np.array([o[0] + q[0], o[1] + q[1] + (0 if s.full else .07), dome * k + R.uniform(-.05, .05)])
        axis = unit(np.array([q[0] * 1.1, q[1] * .8 + .12, .42]) + R.normal(0, .18, 3))
        s.twig((o[0] + q[0] * .35, o[1] + q[1] * .35 - .05, -.12), c, .007, lin(wood) * .6)
        a = unit(np.cross(axis, (.3, 1, .1)))
        b = np.cross(axis, a)
        new = R.random() < young
        base = colours[R.integers(len(colours))]
        for i in range(R.integers(*count)):
            g = i * 2.39996 + R.normal(0, .2)
            tilt = math.radians(R.uniform(38, 100))
            d = axis * math.cos(tilt) + (a * math.cos(g) + b * math.sin(g)) * math.sin(tilt)
            col = tone((170, 150, 98) if new and i % 3 else base)
            s.leaf(c + d * .012, d, R.uniform(*size) * (.8 if new else 1), width * R.uniform(.8, 1.15), hang * R.uniform(.5, 1.4), col, .45, R.normal(0, .5))
        if R.random() < panicle:
            for i in range(26):
                h = R.uniform(.03, .24)
                g = R.uniform(0, math.tau)
                w = .05 * (1.15 - h / .24)
                e = c + axis * h + (a * math.cos(g) + b * math.sin(g)) * w
                s.twig(c + axis * h * .85, e, .0028, tone((184, 146, 112), .1))


def spray(s, o, n, radius, colours, size, width, per, dome=.3, gap=.12, hang=.15, wide=.5, wood=(96, 88, 74), droop_twig=.1, reach=.30, thick=.006):
    """Twigs with leaves on both sides."""
    s.o, s.full = np.array(o), dome < .1
    for q in discs(n, radius, gap):
        k = 1 - (np.hypot(*q) / radius) ** 2
        c = np.array([o[0] + q[0] * .72, o[1] + q[1] * .72, dome * k + R.uniform(-.06, .06)])
        d = unit(np.array([q[0], q[1] + .06, .20 * radius]) + R.normal(0, .12, 3))
        e = c + d * reach * R.uniform(.7, 1.1)
        s.twig(c - d * .22, e, thick, lin(wood) * R.uniform(.7, 1.))
        side = unit(np.cross(d, (0, .2, 1)))
        base = colours[R.integers(len(colours))]
        for i in range(per):
            t = (i + .5) / per
            sg = 1 if i % 2 else -1
            v = unit(d * R.uniform(.45, .9) + side * sg + np.array([0, 0, R.uniform(-.3, .5)]))
            s.leaf(c - d * .08 + (e - c + d * .08) * t, v, R.uniform(*size), width * R.uniform(.8, 1.2), hang * R.uniform(.3, 1.5), tone(base), wide, R.normal(0, .6))


def render(s, name, rows=4):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in s.v], [], s.f)
    for key, data in (("c", s.c), ("k", s.k)):
        at = me.color_attributes.new(key, "FLOAT_COLOR", "POINT")
        a = np.ones((len(s.v), 4), np.float32)
        d = np.asarray(data, np.float32)
        a[:, :d.shape[1]] = d
        at.data.foreach_set("color", a.ravel())
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, L = m.node_tree.nodes, m.node_tree.links
    n.clear()
    out, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission")
    col, key, ao, geo = n.new("ShaderNodeVertexColor"), n.new("ShaderNodeVertexColor"), n.new("ShaderNodeAmbientOcclusion"), n.new("ShaderNodeNewGeometry")
    col.layer_name, key.layer_name = "c", "k"
    ao.inputs["Distance"].default_value, ao.samples = .22, 12
    sep = n.new("ShaderNodeSeparateColor")
    L.new(key.outputs["Color"], sep.inputs["Color"])

    def math_(op, a, b, clamp=False):
        x = n.new("ShaderNodeMath")
        x.operation, x.use_clamp = op, clamp
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                x.inputs[i].default_value = v
            else:
                L.new(v, x.inputs[i])
        return x.outputs[0]
    rib = math_("LESS_THAN", sep.outputs["Red"], .10)                       # pale rib along the middle
    nrm = n.new("ShaderNodeSeparateXYZ")
    L.new(geo.outputs["Normal"], nrm.inputs["Vector"])
    face = math_("ADD", .72, math_("MULTIPLY", math_("ABSOLUTE", nrm.outputs["Z"], 0), .34))
    sky = math_("ADD", 1., math_("MULTIPLY", nrm.outputs["Y"], .16))
    a = math_("POWER", ao.outputs["AO"], 1.25)
    k = math_("MULTIPLY", math_("MULTIPLY", math_("ADD", .30, math_("MULTIPLY", a, .82)), face), math_("MULTIPLY", sky, math_("ADD", 1., math_("MULTIPLY", rib, .28))))
    mul = n.new("ShaderNodeVectorMath")
    mul.operation = "SCALE"
    L.new(col.outputs["Color"], mul.inputs[0])
    L.new(k, mul.inputs["Scale"])
    L.new(mul.outputs[0], em.inputs["Color"])
    L.new(em.outputs[0], out.inputs["Surface"])
    me.materials.append(m)
    cam = bpy.data.cameras.new("c")
    cam.type, cam.ortho_scale = "ORTHO", 4 * CELL
    co = bpy.data.objects.new("c", cam)
    co.location = (2 * CELL, rows / 2 * CELL, 10)
    sc.collection.objects.link(co)
    sc.camera = co
    sc.render.engine = "CYCLES"
    sc.cycles.samples, sc.cycles.use_denoising = 48, False
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.filter_width = 1.1
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = 4 * PX, rows * PX
    sc.view_settings.view_transform, sc.view_settings.look = "Standard", "None"
    sc.render.image_settings.file_format, sc.render.image_settings.color_mode = "PNG", "RGBA"
    sc.render.filepath = os.path.join(OUT, name + "_raw.png")
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(sc.render.filepath)
    im.colorspace_settings.name = "Non-Color"
    a = np.empty(im.size[0] * im.size[1] * 4, np.float32)
    im.pixels.foreach_get(a)
    a = a.reshape(im.size[1], im.size[0], 4)                                # row 0 at the bottom, as the t of an OBJ
    os.remove(sc.render.filepath)
    return a


def cell(i, j):
    return (i + .5) * CELL, (j + .5) * CELL


def bark(rgb, streak, seed, blotch=.25):
    """Tileable in u (around the trunk)."""
    r = np.random.default_rng(seed)
    f = np.fft.fft2(r.normal(size=(PX, PX)))
    ky, kx = np.meshgrid(np.fft.fftfreq(PX) * PX, np.fft.fftfreq(PX) * PX, indexing="ij")
    out = np.zeros((PX, PX))
    for sy, sx, w in ((5, 26 * streak, 1.), (14, 60, .7), (40, 150, .45), (2.5, 3, blotch * 3)):
        n = np.real(np.fft.ifft2(f * np.exp(-(ky / sy) ** 2 - (kx / sx) ** 2)))
        out += w * n / n.std()
    out = out / out.std()
    crack = np.clip(-out - .55, 0, 1.5)
    c = np.array(rgb)[None, None] / 255 * (1 + .11 * out)[..., None] * (1 - .20 * crack)[..., None]
    return np.clip(np.dstack([c, np.ones((PX, PX))]), 0, 1)


def finish(a, name, opaque, barks):
    """Colour under the holes, so that no light border appears far away; opaque cells filled with their own shade."""
    for (i, j) in [(i, j) for i in range(4) for j in range(a.shape[0] // PX)]:
        c = a[j * PX:(j + 1) * PX, i * PX:(i + 1) * PX]
        if (i, j) in barks:
            c[:] = bark(*barks[(i, j)])
            continue
        al = c[..., 3:4]
        if al.max() == 0:
            continue
        mean = (c[..., :3] * al).sum((0, 1)) / al.sum()
        if (i, j) in opaque:
            c[..., :3] = c[..., :3] * al + mean * .55 * (1 - al)
            c[..., 3] = 1
            continue
        fill, w = c[..., :3] * al, al.copy()
        for k in (1, 2, 4, 8, 16, 32):
            f2, w2 = fill.copy(), w.copy()
            for dy, dx in ((k, 0), (-k, 0), (0, k), (0, -k)):
                f2 += np.roll(fill, (dy, dx), (0, 1))
                w2 += np.roll(w, (dy, dx), (0, 1))
            fill, w = f2, w2
        g = np.where(w > 1e-4, fill / np.maximum(w, 1e-4), mean)
        c[..., :3] = np.where(al > .55, c[..., :3], g * .92)
        c[..., 3] = np.clip(al[..., 0] * 1.25, 0, 1)
        m = 6                                                               # nothing touches the border of the cell
        for q in (c[:m], c[-m:], c[:, :m], c[:, -m:]):
            q[..., 3] = 0
    im = bpy.data.images.new(name, a.shape[1], a.shape[0], alpha=True)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(a.astype(np.float32).ravel())
    im.filepath_raw = os.path.join(OUT, name + ".png")
    im.file_format = "PNG"
    im.save()
    print("OK   ", name)


dim = lambda cs, k: [tuple(k * v for v in c) for c in cs]


def mango():
    """Two trees of the front lawn."""
    NORTE, SUR = [(82, 100, 48), (72, 90, 44), (94, 110, 56)], [(114, 124, 72), (100, 112, 62), (130, 136, 84)]
    s = Sheet()
    for i in range(3):
        rosettes(s, cell(i, 0), 34, .60, NORTE, count=(10, 16), gap=.16)
    rosettes(s, cell(3, 0), 13, .56, NORTE, count=(9, 14), gap=.22, hang=.75)                                  # loose, for the edges
    for i in range(3):
        rosettes(s, cell(i, 1), 27, .59, SUR, count=(9, 15), gap=.18, hang=.6, young=(.05, .30, .12)[i], panicle=(.0, .25, .10)[i])
    rosettes(s, cell(3, 1), 11, .55, SUR, count=(8, 13), gap=.23, hang=.9, young=.10, panicle=.10)
    rosettes(s, cell(0, 2), 34, .60, dim(NORTE, .52), count=(10, 16), gap=.16)
    rosettes(s, cell(1, 2), 30, .60, dim(SUR, .52), count=(9, 15), gap=.17, hang=.6)
    rosettes(s, cell(2, 2), 60, .74, dim(NORTE, .60), count=(10, 15), gap=.13, dome=.05)
    rosettes(s, cell(3, 2), 60, .74, dim(SUR, .55), count=(10, 15), gap=.13, dome=.05)
    finish(render(s, "SKTL_Mango"), "SKTL_Mango", {(2, 2), (3, 2)}, {(0, 3): ((84, 78, 67), 1., 1), (1, 3): ((116, 108, 94), 1.2, 2), (2, 3): ((74, 68, 58), .8, 3), (3, 3): ((110, 104, 92), 1., 4)})


def arboles():
    """Garden, car park and the light tree beside the walk."""
    HOJA, JARDIN = [(78, 100, 48), (68, 90, 42), (92, 112, 56)], [(98, 110, 56), (86, 100, 50), (112, 122, 66)]
    SOMBRILLA, CLARO, ARBUSTO = [(108, 118, 66), (94, 106, 58), (122, 130, 76)], [(150, 146, 74), (128, 132, 66), (166, 156, 92)], [(134, 146, 98), (118, 134, 84), (156, 162, 118)]
    s = Sheet()
    for i in range(2):
        spray(s, cell(i, 0), 62, .60, HOJA, (.10, .15), .062, 9, gap=.11)
    spray(s, cell(2, 0), 62, .60, dim(HOJA, .52), (.10, .15), .062, 9, gap=.11)
    spray(s, cell(3, 0), 100, .74, dim(HOJA, .58), (.10, .15), .065, 9, gap=.09, dome=.05)
    for i in range(2):
        spray(s, cell(i, 1), 52, .59, JARDIN, (.13, .19), .062, 8, gap=.12, hang=.35, wide=.45)
    spray(s, cell(2, 1), 52, .59, dim(JARDIN, .52), (.13, .19), .062, 8, gap=.12, hang=.35, wide=.45)
    spray(s, cell(3, 1), 90, .74, dim(JARDIN, .56), (.13, .19), .065, 8, gap=.10, dome=.05)
    for i in range(3):
        spray(s, cell(i, 2), 62, .61, dim(SOMBRILLA, (1, 1, .66)[i]), (.040, .060), .020, 26, gap=.11, hang=.1, reach=.34, thick=.004)
    spray(s, cell(3, 2), 17, .56, CLARO, (.055, .085), .036, 7, gap=.20, hang=.2, wood=(150, 140, 120), reach=.36, thick=.007)
    spray(s, cell(0, 3), 20, .58, CLARO, (.055, .085), .036, 8, gap=.19, hang=.2, wood=(150, 140, 120), reach=.36, thick=.007)
    spray(s, cell(1, 3), 40, .58, ARBUSTO, (.09, .14), .045, 8, gap=.14, hang=.1, wood=(140, 134, 116), reach=.30)
    finish(render(s, "SKTL_Arboles"), "SKTL_Arboles", {(3, 0), (3, 1)}, {(2, 3): ((104, 98, 86), 1., 5), (3, 3): ((160, 150, 130), 1.2, 6)})


def setos():
    """Ixora of the walks with its orange flowers, and the yellow-green hedge of the north lawn. The figures are twice the real ones: the cell is 0.75 m."""
    IXORA, AMARILLO = [(108, 124, 58), (88, 106, 50), (128, 136, 66), (148, 148, 78)], [(158, 162, 76), (140, 148, 68), (172, 172, 92)]

    def flowers(s, o, n, radius, colours, dome):
        s.o = np.array(o)
        for q in discs(n, radius, .16):
            c = np.array([o[0] + q[0], o[1] + q[1], dome * (1 - (np.hypot(*q) / radius) ** 2) + .16])
            base = colours[R.integers(len(colours))]
            for _ in range(70):
                v = unit(R.normal(0, 1, 3) * (1, .8, .7) + (0, .3, .6))
                s.leaf(c + v * .055, unit(v + R.normal(0, .5, 3)), .05, .030, 0, tone(base, .12), .6, R.normal(0, 1))
    s = Sheet()
    for i in range(2):
        spray(s, cell(i, 0), 56, .62, IXORA, (.12, .19), .068, 10, gap=.12, hang=.0)
        flowers(s, cell(i, 0), (9, 4)[i], .55, [(232, 112, 56), (238, 132, 70), (214, 92, 48)], .3)
    spray(s, cell(2, 0), 26, .60, IXORA, (.12, .18), .062, 9, gap=.17, hang=-.1, reach=.38)
    flowers(s, cell(2, 0), 2, .4, [(232, 112, 56)], .3)
    spray(s, cell(3, 0), 100, .74, dim(IXORA, .66), (.12, .18), .068, 9, gap=.09, dome=.05)
    for i in range(2):
        spray(s, cell(i, 1), 60, .62, AMARILLO, (.07, .11), .046, 12, gap=.12, hang=.0)
    spray(s, cell(2, 1), 26, .60, AMARILLO, (.07, .11), .046, 11, gap=.17, hang=-.1, reach=.38)
    spray(s, cell(3, 1), 100, .74, dim(AMARILLO, .62), (.07, .11), .046, 12, gap=.09, dome=.05)
    finish(render(s, "SKTL_Setos", 2), "SKTL_Setos", {(3, 0), (3, 1)}, {})


for job in (mango, arboles, setos):
    if job.__name__.capitalize() in WANT:
        R = np.random.default_rng(7)
        job()
