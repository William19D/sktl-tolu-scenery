"""Own trees and hedges of SKTL as finished OBJ8 files -> objects/xplane/SKTL_*.obj.  Needs numpy:
python tolu/tools/trees.py tolu/objects/xplane [name ...]     (leaf pictures: tools/leaf_atlas.py)
Crown and trunk sizes: research/evidence.md, "Own trees". Local axes: x to the right, y forward, z up; the trunk stands at the origin."""
import math
import os
import sys

import numpy as np

OUT = sys.argv[1]
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
UP = np.array([0, 0, 1.])


def fib(n, jitter=0., r=None):
    i = np.arange(n) + .5
    z, g = 1 - 2 * i / n, i * 2.399963
    q = np.sqrt(1 - z * z)
    v = np.stack([q * np.cos(g), q * np.sin(g), z], 1)
    return unit(v + r.normal(0, jitter, v.shape)) if jitter else v


def ico(sub):
    g = (1 + 5 ** .5) / 2
    v = unit(np.array([(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)], float))
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11),
         (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(sub):
        v, new, mid = list(v), [], {}

        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in mid:
                mid[k] = len(v)
                v.append(unit(v[a] + v[b]))
            return mid[k]
        for a, b, c in f:
            ab, bc, ca = m(a, b), m(b, c), m(c, a)
            new += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        f = new
    return np.array(v), np.array(f)


class Obj:
    """Triangles of one texture in several distances."""

    def __init__(s, sheet, rows=4):
        s.sheet, s.rows, s.v, s.n, s.lods = sheet, rows, [], 0, []

    def lod(s, near, far):
        s.lods.append((near, far, []))

    def add(s, p, n, uv, tri):
        s.v.append(np.hstack([p, n, uv]))
        s.lods[-1][2].append(np.asarray(tri) + s.n)
        s.n += len(p)

    def uv(s, cell, q):
        """q in 0..1 of the cell; a hair inside its border."""
        return np.stack([(cell[0] + .006 + .988 * q[..., 0]) / 4, (cell[1] + .006 + .988 * q[..., 1]) / s.rows], -1)

    def cards(s, c, n, shade, size, cells, r, both=True, bend=.16, upright=1., under=None):
        """Leaf cards: centre, direction they look at, normal for the light, size, cell. Five points each, the middle one pushed out."""
        m = len(c)
        if not m:
            return
        if not both:                                                       # one face only: it must look to the lit side
            n = np.where((n * shade).sum(1, keepdims=True) < .5, unit(n + shade * 1.5), n)
        g = UP * upright + r.normal(0, .22, (m, 3))
        flat = np.abs(n[:, 2]) > .8
        g[flat] = np.hstack([r.normal(0, 1, (flat.sum(), 2)), np.zeros((flat.sum(), 1))])
        x = unit(np.cross(g, n))
        y = np.cross(n, x)
        size = np.broadcast_to(size, (m,))[:, None]
        quad = np.array([(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5), (0, 0)])
        p = np.stack([c + size * (x * a + y * b + n * (bend if a == b == 0 else -bend * .4)) for a, b in quad], 1)
        sh = np.stack([unit(shade + .30 * (x * a + y * b) * 2) for a, b in quad], 1)
        q = np.tile(quad + .5, (m, 1, 1))
        flip = r.random(m) < .5
        q[flip, :, 0] = 1 - q[flip, :, 0]
        uv = np.stack([s.uv(k, u) for k, u in zip(cells, q)])
        t = np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
        tri = (np.arange(m)[:, None, None] * 5 + t).reshape(-1, 3)
        s.add(p.reshape(-1, 3), sh.reshape(-1, 3), uv.reshape(-1, 2), tri)
        if both:
            back = sh if under is None else unit(sh * (1, 1, -.25) + (0, 0, -.35))
            if under is not None:
                uv = np.stack([s.uv(under, u) for u in q])
            s.add(p.reshape(-1, 3), back.reshape(-1, 3), uv.reshape(-1, 2), tri[:, ::-1])

    def core(s, c, rad, sub, cell, r, zmin=None):
        v, f = ico(sub)
        k = 1 + r.normal(0, .05, (len(v), 1))
        p = c + v * k * rad
        if zmin is not None:
            p[:, 2] = np.maximum(p[:, 2], zmin)
        tp = p[f]
        nn = unit(v / rad)[f] * (1, 1, 1)
        fn = unit(np.cross(tp[:, 1] - tp[:, 0], tp[:, 2] - tp[:, 0]))
        bad = np.einsum("ijk,ik->ij", nn, fn) < .1                             # flattened underside
        nn = np.where(bad[..., None], fn[:, None], nn)
        a = np.argmax(np.abs(fn), 1)
        q = np.stack([np.delete(tp[i], a[i], 1) for i in range(len(tp))])
        lo = q.min(1, keepdims=True)
        span = np.maximum((q.max(1, keepdims=True) - lo).max(-1, keepdims=True), 1.4)
        q = (q - lo) / span
        s.add(tp.reshape(-1, 3), nn.reshape(-1, 3), s.uv(cell, q).reshape(-1, 2), np.arange(len(tp) * 3).reshape(-1, 3))

    def tube(s, pts, rad, cell, sides=9, flare=0.):
        pts, rad = np.asarray(pts, float), np.asarray(rad, float)
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
        n = max(2, math.ceil(d[-1] / (.7 if sides > 6 else 1.4)) + 1)
        t = np.linspace(0, d[-1], n)
        k = np.linspace(0, 1, len(pts))                                     # smooth through the given points
        smooth = lambda y: np.interp(t, np.linspace(0, d[-1], 41), _spline(d, y, np.linspace(0, d[-1], 41))) if len(pts) > 2 else np.interp(t, d, y)
        p = np.stack([smooth(pts[:, i]) for i in range(3)], 1)
        w = np.interp(t, d, rad)
        w = w * (1 + flare * np.exp(-np.maximum(p[:, 2], 0) / .28))
        tan = unit(np.gradient(p, axis=0))
        x = unit(np.cross(tan, (.31, .95, .05)))
        y = np.cross(tan, x)
        g = np.linspace(0, math.tau, sides + 1)
        ring = x[:, None] * np.cos(g)[None, :, None] + y[:, None] * np.sin(g)[None, :, None]
        wob = 1 + .09 * np.sin(g * 3 + 1)[None, :, None] * (flare > 0)
        v = p[:, None] + ring * w[:, None, None] * wob
        uv = s.uv(cell, np.stack(np.broadcast_arrays(np.linspace(0, 1, sides + 1)[None], (np.arange(n) % 2)[:, None] * .5 + .2), -1))
        i = (np.arange(n - 1)[:, None] * (sides + 1) + np.arange(sides)[None]).ravel()
        j = i + sides + 1
        s.add(v.reshape(-1, 3), ring.reshape(-1, 3), uv.reshape(-1, 2), np.r_[np.stack([i, i + 1, j + 1], 1), np.stack([i, j + 1, j], 1)])

    def write(s, name, note):
        v = np.vstack(s.v)
        v = np.stack([v[:, 0], v[:, 2], -v[:, 1], v[:, 3], v[:, 5], -v[:, 4], v[:, 6], v[:, 7]], 1)
        idx, parts, at = [], [], 0
        for near, far, tri in s.lods:
            t = np.vstack(tri)[:, ::-1]                                    # X-Plane: clockwise seen from outside
            idx.append(t.ravel())
            parts.append((near, far, at, t.size))
            at += t.size
        idx = np.concatenate(idx)
        out = ["I", "800", "OBJ", "", f"# {note}", f"TEXTURE {s.sheet}.png", "GLOBAL_no_blend 0.45", "GLOBAL_specular 0.0", f"POINT_COUNTS {len(v)} 0 0 {len(idx)}", ""]
        out += ["VT %.3f %.3f %.3f %.3f %.3f %.3f %.5f %.5f" % tuple(r) for r in v]
        n10 = len(idx) // 10 * 10
        out += ["IDX10 " + " ".join(map(str, r)) for r in idx[:n10].reshape(-1, 10)] + [f"IDX {i}" for i in idx[n10:]]
        for near, far, a, n in parts:
            out += [f"ATTR_LOD {near} {far}", f"TRIS {a} {n}"]
        with open(os.path.join(OUT, name + ".obj"), "w", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        lo, hi = v[:, :3].min(0), v[:, :3].max(0)
        print(f"OK    {name}: triangles {' / '.join(str(p[3] // 3) for p in parts)}, x {lo[0]:.1f}..{hi[0]:.1f}, y {-hi[2]:.1f}..{-lo[2]:.1f}, z {lo[1]:.1f}..{hi[1]:.1f}")


def _spline(x, y, q):
    """Catmull-Rom through the points."""
    m = np.gradient(y, x)
    i = np.clip(np.searchsorted(x, q) - 1, 0, len(x) - 2)
    h = x[i + 1] - x[i]
    t = (q - x[i]) / h
    return (2 * t ** 3 - 3 * t ** 2 + 1) * y[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i] + (-2 * t ** 3 + 3 * t ** 2) * y[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1]


LODS = ((0, 260, 1, 1.), (260, 900, 4, 1.85), (900, 4500, 14, 3.1))


def crown(name, note, sheet, cells, dark, loose, corecell, main, trunks, bark, seed, small=(1.05, 1.7), step=.86, card=(1.0, 1.4), zmin=1.6, keep=None, pockets=.32, core=.84):
    """Dense crown: big lobes covered with small ones, and those with leaf cards.
    main: (centre, radii); keep(p) -> False where nothing may grow; trunks: (points, radii)."""
    r = np.random.default_rng(seed)
    o = Obj(sheet)
    C, Q = np.array([m[0] for m in main], float), np.array([m[1] for m in main], float)
    lobes = []
    for c, q in zip(C, Q):
        area = 4 * math.pi * ((q[0] * q[1]) ** 1.6 / 3 + (q[0] * q[2]) ** 1.6 / 3 + (q[1] * q[2]) ** 1.6 / 3) ** (1 / 1.6)
        for d in fib(round(area / 3.3), .10, r):
            rs = r.uniform(*small)
            p = c + d * (q - rs * .62)
            if p[2] - rs * .75 < zmin:
                p[2] = zmin + rs * .75
            inner = (((p - C) / (Q - rs * .62)) ** 2).sum(1)
            if (inner < .90).any() or (keep and not keep(p)):
                continue
            if lobes and min(np.linalg.norm(p - l[0]) for l in lobes) < rs * .85:
                continue
            lobes.append((p, rs, unit((p - c) / q)))
    P, S, G = np.array([l[0] for l in lobes]), np.array([l[1] for l in lobes]), np.array([l[2] for l in lobes])
    mid = C.mean(0)
    pts = []
    for i in range(len(P)):
        for d in fib(round(4 * math.pi * S[i] ** 2 / step ** 2 * 2.1), .12, r):
            out = d @ G[i]
            p = P[i] + d * S[i] * r.uniform(.86, 1.04)
            if out < -.15 or p[2] < zmin - .1 or (keep and not keep(p)):
                continue
            far = np.linalg.norm(p - P, axis=1) / S
            far[i] = 9
            if (far < .80).any():
                continue
            deep = out < pockets or far.min() < .98 or d[2] < -.45
            pts.append((p, d, G[i], deep, d[2]))
    r.shuffle(pts)
    p, d, g = (np.array([q[k] for q in pts]) for k in (0, 1, 2))
    deep, dz = np.array([q[3] for q in pts]), np.array([q[4] for q in pts])
    n = unit(d + r.normal(0, .42, d.shape) + (0, 0, .10))
    shade = unit(.50 * d + .40 * g + (0, 0, .28))
    low = p[:, 2] < zmin + 1.1
    pick = [loose if (low[i] and r.random() < .6) or r.random() < .07 else dark if deep[i] and r.random() < .85 else cells[r.integers(len(cells))] for i in range(len(p))]
    for k, (near, far, every, big) in enumerate(LODS):
        o.lod(near, far)
        sel = np.arange(0, len(p), every)
        o.cards(p[sel], n[sel], shade[sel], r.uniform(*card, len(sel)) * big, [pick[i] if every == 1 or pick[i] != loose else cells[0] for i in sel], r, both=k == 0)
        for c, q in zip(C, Q):
            o.core(c, q * core, 2 if k < 1 else 1, corecell, r, zmin + .45)
        if k == 0:
            for c, q in zip(P, S):
                o.core(c, q * .74, 0, corecell, r, zmin + .15)
        for pt, rad in trunks:
            if k == 0 or rad[0] > .12:
                o.tube(pt, rad, bark, (10, 6, 4)[k], .35 if pt[0][2] < 0 and k == 0 else 0.)
    o.write(name, note)


def layered(name, note, height, tiers, seed, spread=1.):
    """Umbrella tree: a bare trunk that forks, long limbs and thin flat layers of fine leaves."""
    r = np.random.default_rng(seed)
    o = Obj("SKTL_Arboles")
    fork = height * .36
    trunk = [(0, 0, -.4), (.05, -.05, fork * .5), (-.08, .10, fork)]
    limbs, plates = [], []
    for i in range(tiers):
        a = i * 2.39996 + r.normal(0, .25)
        reach = spread * (r.uniform(2.6, 5.6) if i else .6)
        z = height * (.97 - .20 * (reach / 5.6) ** 1.6 - (.12 if i % 3 == 2 else 0)) + r.normal(0, .25)
        e = np.array([math.cos(a) * reach, math.sin(a) * reach, z - .35])
        s0 = np.array([-.08, .10, fork * r.uniform(.82, 1.0)])
        limbs.append(([s0, s0 + (e - s0) * (.30, .30, .45), s0 + (e - s0) * (.72, .72, .84), e], (.13, .10, .065, .03)))
        plates.append((e + (0, 0, .3), r.uniform(1.7, 2.7) * spread))
    P, N = [], []
    for c, q in plates:
        for _ in range(round(q * q * 5.2)):
            a, h = r.uniform(0, math.tau), math.sqrt(r.random()) * q
            P.append(c + (math.cos(a) * h, math.sin(a) * h, .38 * (1 - (h / q) ** 2) + r.normal(0, .10)))
            N.append(unit(np.array([math.cos(a) * h / q * .5, math.sin(a) * h / q * .5, 1.]) + r.normal(0, .30, 3)))
    P, N = np.array(P), np.array(N)
    q = r.permutation(len(P))
    P, N = P[q], N[q]
    pick = [((0, 2), (1, 2))[r.integers(2)] for _ in P]
    for k, (near, far, every, big) in enumerate(LODS):
        o.lod(near, far)
        sel = np.arange(0, len(P), every)
        o.cards(P[sel], N[sel], unit(N[sel] * .6 + (0, 0, .5)), r.uniform(1.25, 1.7, len(sel)) * big, [pick[i] for i in sel], r, True, .08, under=(2, 2))
        o.tube(trunk, (.27, .22, .18), (2, 3), (10, 6, 4)[k], .5 if k == 0 else 0.)
        for pt, rad in limbs:
            if k < 2:
                o.tube(pt, rad, (2, 3), (6, 4)[k])
    o.write(name, note)


def light(name, note, height, width, stems, cells, card, count, bark, seed, base=.35, r0=.05, dense=False):
    """Small open tree or shrub: thin forked stems that show between few leaves."""
    r = np.random.default_rng(seed)
    o = Obj("SKTL_Arboles")
    tubes, tips = [], []
    for i in range(stems):
        a = i * math.tau / stems + r.normal(0, .3)
        lean = width * .5 * r.uniform(.35, .75)
        f = np.array([math.cos(a) * .07, math.sin(a) * .07, 0])
        e = np.array([math.cos(a) * lean, math.sin(a) * lean, height * r.uniform(.72, .95)])
        m = f + (e - f) * (.32, .32, .5)
        tubes.append(([f - (0, 0, .3), f + (e - f) * (.10, .10, .22), m, e], (r0, r0 * .9, r0 * .62, r0 * .22)))
        for j in range(5):
            t = r.uniform(base, .85)
            s0 = f + (e - f) * (t * t * .6 + .4 * t, t * t * .6 + .4 * t, t)
            b = a + r.normal(0, 1.2)
            q = s0 + (math.cos(b) * width * .30, math.sin(b) * width * .30, height * r.uniform(.05, .22))
            q[2] = min(q[2], height * .96)
            tubes.append(([s0, s0 + (q - s0) * (.5, .5, .62), q], (r0 * .5, r0 * .34, r0 * .15)))
            tips.append(q)
        tips.append(e)
    tips = np.array(tips)
    P = tips[r.integers(len(tips), size=count)] + r.normal(0, .17 * width / 3, (count, 3))
    P[:, 2] = np.clip(P[:, 2], card[1] * .45, height - card[0] * .3)
    mid = np.array([0, 0, height * .55])
    N = unit(unit(P - mid) + r.normal(0, .45, P.shape))
    for k, (near, far, every, big) in enumerate(((0, 160, 1, 1.), (160, 600, 2, 1.3), (600, 1800, 5, 1.9))):
        o.lod(near, far)
        sel = np.arange(0, count, every)
        o.cards(P[sel], N[sel], unit(N[sel] + (0, 0, .5)), r.uniform(*card, len(sel)) * big, [cells[r.integers(len(cells))] for _ in sel], r, True, .14)
        for pt, rad in tubes:
            if k == 0 or (k == 1 and rad[0] >= r0):
                o.tube(pt, rad, bark, 6 if k == 0 else 4)
    o.write(name, note)


def hedge(name, note, length, width, height, row, seed, flowers=.45, ragged=.05, loose=.10):
    """Two metres of clipped hedge along +y; the ends close it, the foot enters the ground."""
    r = np.random.default_rng(seed)
    o = Obj("SKTL_Setos", 2)
    w = width / 2
    P, N = [], []
    for y in np.arange(.07, length, .138):
        for a in np.linspace(-1, 1, 11):
            if abs(a) <= .42:                                               # top
                p, n = (a / .42 * w * .86, height - .04 - .05 * abs(a / .42) ** 3), (a * .7, 0, 1.)
            else:
                t = (abs(a) - .42) / .58
                p, n = (math.copysign(w * (.95 + .06 * math.sin(t * math.pi)), a), height * (1 - t) * .88 + .10), (math.copysign(1., a), 0, .30 - .15 * t)
            P.append((p[0] + r.normal(0, ragged * .7), y + r.normal(0, .05), p[1] + r.normal(0, ragged)))
            N.append(unit(np.array(n) + r.normal(0, .26, 3)))
    for y, s in ((.03, -1), (length - .03, 1)):
        for x in np.linspace(-w * .8, w * .8, 5):
            for z in np.linspace(.12, height * .86, 4):
                P.append((x + r.normal(0, .03), y, z))
                N.append(unit(np.array([0, s, .15]) + r.normal(0, .2, 3)))
    P, N = np.array(P), np.array(N)
    q = r.permutation(len(P))
    P, N = P[q], N[q]
    shade = unit(N * .7 + (0, 0, .35))
    pick = [(2, row) if r.random() < loose else (0, row) if r.random() < flowers and P[i, 2] > height * .35 else (1, row) for i in range(len(P))]
    ring = np.array([(-w * .92, -.25), (-w * .95, height * .5), (-w * .86, height * .89), (0, height * .93), (w * .86, height * .89), (w * .95, height * .5), (w * .92, -.25)])
    for k, (near, far, every, big) in enumerate(((0, 130, 1, 1.), (130, 420, 3, 1.55), (420, 1500, 9, 2.2))):
        o.lod(near, far)
        sel = np.arange(0, len(P), every)
        o.cards(P[sel], N[sel], shade[sel], r.uniform(.29, .41, len(sel)) * big, [pick[i] for i in sel], r, both=k == 0, bend=.14)
        v, nn, uv, tri = [], [], [], []
        for a, b in zip(ring, ring[1:]):
            e = b - a
            m = unit(np.array([-e[1], 0, e[0]]))
            m = m if m @ np.array([a[0], 0, a[1] - height * .4]) > 0 else -m
            i = len(v)
            v += [(a[0], .05, a[1]), (a[0], length - .05, a[1]), (b[0], length - .05, b[1]), (b[0], .05, b[1])]
            nn += [m] * 4
            uv += [(0, 0), (1, 0), (1, np.linalg.norm(e)), (0, np.linalg.norm(e))]
            tri += [(i, i + 1, i + 2), (i, i + 2, i + 3)] if np.cross(np.subtract(v[i + 1], v[i]), np.subtract(v[i + 2], v[i])) @ m > 0 else [(i, i + 2, i + 1), (i, i + 3, i + 2)]
        for y, s in ((.05, -1), (length - .05, 1)):
            i = len(v)
            v += [(x, y, z) for x, z in ring]
            nn += [(0, s, 0)] * len(ring)
            uv += [((x + w) / 2 / w, (z + .25) / (height + .3)) for x, z in ring]
            for j in range(1, len(ring) - 1):
                tri.append((i, i + j, i + j + 1) if s > 0 else (i, i + j + 1, i + j))
        f = np.array(tri)
        o.add(np.array(v), np.array(nn, float), o.uv((3, row), np.clip(np.array(uv), 0, 1)), f)
    o.write(name, note)


# ------------------------------------------------------------------------------------------------------------------------------------- the trees
M, A = "SKTL_Mango", "SKTL_Arboles"
N1, S1 = [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)]
JOBS = {
    # x = t + 147.8, y = s + 1068.0. Two domes; over the path at y 3.3 to 6.95 nothing hangs below 2.3 m; the wall of the terminal is at x -6.9
    "Mango_Norte": lambda: crown("SKTL_Mango_Norte", "Mango tree of the north lawn, video of February 2024", M, N1, (0, 2), (3, 0), (2, 2),
                                 [((.4, -3.2, 4.75), (4.4, 5.4, 3.75)), ((-.7, 4.4, 5.1), (4.1, 4.3, 3.65)), ((1.0, .7, 4.5), (4.5, 5.7, 3.5))],
                                 [([(.2, -2.6, -.4), (.15, -2.55, .8), (.3, -2.7, 2.0), (.5, -3.2, 4.2)], (.44, .36, .31, .22)), ([(.25, -2.6, 1.3), (-.6, -1.2, 2.4), (-1.2, .3, 4.0)], (.24, .20, .13)),
                                  ([(.3, -2.7, 1.5), (1.1, -4.4, 2.6), (1.4, -6.0, 4.0)], (.22, .18, .11)), ([(-.6, 1.9, -.4), (-.6, 1.95, .8), (-.7, 2.6, 2.2), (-.7, 4.1, 4.4)], (.36, .29, .25, .18)),
                                  ([(-.65, 2.2, 1.5), (.5, 3.2, 2.7), (1.4, 4.6, 4.0)], (.18, .15, .10))], (0, 3), 11, zmin=1.62,
                                 keep=lambda p: p[0] > (-4.3 if p[2] > 5.4 else -5.0) and not (2.9 < p[1] < 7.3 and p[2] < 2.75)),
    # x = t + 146.9, y = s + 1033.4. Pale pair of trunks at y -1.9, thick dark one at y 1.7 that leans to the south
    "Mango_Sur": lambda: crown("SKTL_Mango_Sur", "Mango tree in front of the doors, video of February 2024", M, S1, (1, 2), (3, 1), (3, 2),
                               [((-1.5, -1.9, 6.4), (2.9, 2.7, 2.6)), ((-1.3, -.2, 7.2), (3.3, 3.2, 2.3)), ((-1.1, 3.3, 6.7), (3.7, 3.6, 2.5)), ((-.6, 6.6, 5.1), (3.5, 3.2, 2.5)), ((.9, -4.2, 4.2), (2.4, 2.1, 1.8)),
                                ((.2, 8.0, 3.75), (2.7, 2.1, 1.9)), ((-.2, 5.3, 4.2), (2.6, 2.0, 1.6))],
                               [([(.1, -1.95, -.4), (.1, -1.9, 1.0), (.0, -1.55, 2.6), (.1, -1.2, 4.6), (.2, -.9, 6.4)], (.20, .165, .15, .13, .07)),
                                ([(.15, -2.1, -.4), (.2, -2.5, .7), (.3, -3.3, 2.0), (.4, -3.9, 3.8), (.4, -3.8, 5.4)], (.21, .17, .15, .12, .07)),
                                ([(0, 1.7, -.4), (0, 1.75, .8), (-.05, 2.15, 1.9), (-.1, 3.0, 3.1), (-.2, 4.1, 5.2)], (.47, .40, .36, .27, .14)),
                                ([(-.02, 1.9, 1.3), (.1, 3.6, 2.6), (.3, 5.9, 3.7), (.5, 8.0, 5.2)], (.30, .25, .19, .10)), ([(-.05, 1.95, 1.6), (0, 1.1, 3.0), (.1, .0, 4.6)], (.20, .16, .09)),
                                ([(.2, 5.0, 3.35), (1.0, 6.9, 3.5), (1.5, 9.0, 4.1)], (.14, .11, .06)), ([(.0, -1.5, 2.8), (-.9, -2.0, 3.8), (-1.8, -2.6, 5.0)], (.10, .08, .05))], (1, 3), 23,
                               small=(.95, 1.6), zmin=2.15, core=.80, keep=lambda p: p[0] > -4.6 and not (-1.6 < p[1] < 3.3 and p[2] < 3.2)),
    "Mango_Joven": lambda: crown("SKTL_Mango_Joven", "Smaller mango of the garden", M, N1, (0, 2), (3, 0), (2, 2), [((0, 0, 4.6), (3.4, 3.3, 3.2)), ((.9, .7, 5.3), (2.5, 2.5, 2.4))],
                                 [([(0, 0, -.4), (0, 0, .8), (.1, .1, 2.0), (.1, .1, 4.5)], (.27, .21, .18, .12)), ([(.05, .05, 1.5), (.8, .7, 2.6), (1.3, 1.1, 4.2)], (.14, .11, .07))], (0, 3), 31, zmin=1.7),
    # garden south of the car park, Street View of April 2014
    "Jardin_Ancho": lambda: crown("SKTL_Jardin_Ancho", "Old wide tree of the garden, Street View 2014", A, [(0, 1), (1, 1)], (2, 1), (1, 1), (3, 1),
                                  [((-2.0, -.6, 6.6), (4.0, 3.9, 3.2)), ((2.6, .9, 7.3), (3.8, 3.7, 3.3)), ((.3, 2.6, 5.8), (3.6, 3.4, 2.7))],
                                  [([(0, 0, -.4), (0, 0, .9), (-.1, .0, 2.2), (-.9, -.2, 4.2), (-1.9, -.5, 6.2)], (.42, .34, .29, .21, .11)), ([(-.05, 0, 1.8), (.9, .4, 3.4), (2.3, .8, 6.4)], (.25, .20, .11)),
                                   ([(-.1, .05, 2.0), (.0, 1.1, 3.6), (.2, 2.3, 5.4)], (.18, .15, .09))], (2, 3), 41, zmin=2.9),
    "Jardin_Alto": lambda: crown("SKTL_Jardin_Alto", "Tall lobed tree of the garden, Street View 2014", A, [(0, 0), (1, 0)], (2, 0), (1, 0), (3, 0),
                                 [((0, 0, 7.0), (4.3, 4.2, 4.2)), ((.8, -.9, 9.7), (3.3, 3.2, 3.0)), ((-1.4, 1.3, 8.6), (3.2, 3.3, 3.2))],
                                 [([(0, 0, -.4), (0, 0, 1.0), (.05, .05, 2.8), (.1, 0, 6.8)], (.46, .37, .31, .20)), ([(.05, .05, 2.2), (-.8, .8, 4.2), (-1.4, 1.2, 7.6)], (.22, .18, .10)),
                                  ([(.05, 0, 2.5), (1.0, -.8, 4.4), (1.6, -1.6, 6.6)], (.20, .16, .09))], (2, 3), 53, zmin=2.8),
    "Laurel": lambda: crown("SKTL_Laurel", "Dense egg-shaped tree beside the guard house, Street View 2014", A, [(0, 0), (1, 0)], (2, 0), (1, 0), (3, 0),
                            [((0, 0, 5.2), (2.9, 2.9, 3.7)), ((.2, -.2, 6.9), (2.2, 2.2, 2.5))], [([(0, 0, -.4), (0, 0, .8), (.05, .05, 2.2), (0, 0, 5.0)], (.30, .23, .20, .12))], (2, 3), 61, zmin=1.9, small=(1.0, 1.5)),
    "Sombrilla_A": lambda: layered("SKTL_Sombrilla_A", "Umbrella tree at the east edge of the car park, Street View 2014", 13.6, 15, 71),
    "Sombrilla_B": lambda: layered("SKTL_Sombrilla_B", "Umbrella tree at the east edge of the car park, Street View 2014", 12.4, 13, 83, .92),
    "Arbolito": lambda: light("SKTL_Arbolito", "Light tree beside the walk to the apron, video of February 2024", 3.95, 3.7, 3, [(3, 2), (0, 3), (0, 3)], (.70, 1.0), 104, (3, 3), 91, .30, .055),
    "Arbusto": lambda: light("SKTL_Arbusto", "Pale shrub behind the hedge of the canopy, video of February 2024", 3.1, 3.4, 7, [(1, 3)], (.70, 1.05), 120, (3, 3), 97, .25, .022),
    "Seto_Ixora_A": lambda: hedge("SKTL_Seto_Ixora_A", "Two metres of the ixora hedge, video of February 2024", 2.06, .98, .97, 0, 101),
    "Seto_Ixora_B": lambda: hedge("SKTL_Seto_Ixora_B", "Two metres of the ixora hedge, video of February 2024", 2.06, 1.02, .92, 0, 103, .30, .07, .20),
    "Seto_Amarillo": lambda: hedge("SKTL_Seto_Amarillo", "Two metres of the yellow-green hedge, Street View 2014", 2.06, .82, .58, 1, 107, .5, .035, .06),
}
for key in sys.argv[2:] or JOBS:
    JOBS[key]()
