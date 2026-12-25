"""Terminal of SKTL, state of August 2026. Plan from the satellite (lean of the roof removed), heights and openings from Street View 2014 (three solved cameras),
paint and the raised fascia from the videos of August 2026, apron side from the video of 2024. See research/evidence.md.
Frames: E(t) looks at the car park (a = -s), W(t) at the apron (a = s), N(s) at the road (a = t), S(s) at the south (a = -t)."""
import math
import os

from aptkit import pieces as pc
from aptkit.mesh import Mesh, logo_layers

AXIS = -1045.5                                                     # entrance
P, D, B = -171.8, -169.95, -155.0                                  # projecting walls, door wall, axis of the apron columns
NORTH, SOUTH_E, SOUTH, END = -1066.9, -1024.9, -1020.0, -1006.4    # north gable, end of the east wall, end of the wide roof, end of the narrow part
FL, WALK = .16, .14
ROOF = [(-173.5, 4.8), (-168, 5.9), (-165.7, 6.32), (-162.4, 6.92), (-159.5, 7.42), (-157.8, 7.68), (-156.3, 7.75), (-153.4, 7.5)]
SLAB = .10
COLS = (-1055.75, -1047.1, -1038.6, -1030.0, -1021.4)


def logo(name):
    """Official mark of an airline (logos.json) for Frame.art()."""
    return logo_layers(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos.json"), name)


def under(t, drop=0.0):
    for (a, z0), (b, z1) in zip(ROOF, ROOF[1:]):
        if a <= t <= b:
            return z0 + (z1 - z0) * (t - a) / (b - a) - SLAB - drop
    raise ValueError(t)


def slats(f, a0, a1, z0, z1, mat, pitch=.19, width=.15, tilt=.07):
    """Open louvres: sloping blades between two heights; z1 may be a function of a (gable under the curved roof)."""
    n = int((max(z1(a0), z1(a1), z1((a0 + a1) / 2)) if callable(z1) else z1) - z0) * 0 + round(((max(z1(a0), z1(a1)) if callable(z1) else z1) - z0) / pitch)
    for i in range(n):
        z = z0 + (i + .5) * pitch
        x0, x1 = a0, a1
        if callable(z1):                                                       # cut the blade where the roof comes down
            pts = [a0 + (a1 - a0) * k / 60 for k in range(61)]
            free = [a for a in pts if z1(a) > z + width / 2]
            if len(free) < 2:
                continue
            x0, x1 = free[0], free[-1]
        elif z + width / 2 > z1:
            continue
        f.sheet([(x0, -.02, z - width / 2), (x1, -.02, z - width / 2), (x1, -.02 - tilt, z + width / 2), (x0, -.02 - tilt, z + width / 2)], mat)


def glazed_door(f, a0, a1, z1, transom=2.37, side=1.15, sill=.5, wall="split_block", open_=0.0):
    """Shop front: two side lights on a block sill, two leaves, transom above. side = width of each side light."""
    mid = (a0 + a1) / 2
    for x0, x1 in ((a0, a0 + side), (a1 - side, a1)):
        f.box(x0, x1, -.20, 0, pc.FOUNDATION, FL + sill, wall)
        f.box(x0, x1, 0, .015, WALK - .05, FL + .28, "royal")
        f.panel(x0, x1, FL + sill, z1, -.10, "glass")
        for z in (FL + sill, transom, z1 - .06):
            f.box(x0, x1, -.13, -.07, z, z + .06, "aluminium")
        for x in (x0, x1 - .06):
            f.box(x, x + .06, -.135, -.065, FL + sill, z1, "aluminium")
    x0, x1 = a0 + side, a1 - side
    f.panel(x0, x1, transom + .05, z1, -.10, "glass")
    for z in (transom, z1 - .06):
        f.box(x0, x1, -.13, -.07, z, z + .06, "aluminium")
    f.box(mid - .03, mid + .03, -.13, -.07, transom, z1, "aluminium")
    for x, k in ((x0, 1), (x1, -1)):                                           # the leaves
        w = (x1 - x0) / 2 - .02
        g = f.at(x, -.10, 0, k * open_ if k > 0 else 180 + k * open_)
        g.box(0, w, -.025, .025, FL + .02, FL + .12, "aluminium")
        g.box(0, w, -.025, .025, transom - .10, transom - .01, "aluminium")
        g.box(0, w, -.02, .02, FL + .95, FL + 1.03, "aluminium")
        for y in (0, w - .07):
            g.box(y, y + .07, -.028, .028, FL + .02, transom - .01, "aluminium")
        g.sheet([(.07, 0, FL + .12), (w - .07, 0, FL + .12), (w - .07, 0, transom - .10), (.07, 0, transom - .10)], "glass")
        g.tube((w - .05, .06, FL + .85), (w - .05, .06, FL + 1.35), .015, "steel", 6)
        for z in (FL + .90, FL + 1.30):
            g.tube((w - .05, .0, z), (w - .05, .065, z), .010, "steel", 5)


def grid(f, a0, a1, z0, z1, cols, rows, b=-.10, glass="glass_green", bar=.055, frame="metal_white"):
    """Window wall with square panes."""
    f.panel(a0, a1, z0, z1, b, glass)
    for i in range(cols + 1):
        x = a0 + (a1 - a0) * i / cols
        f.box(x - bar / 2, x + bar / 2, b - .035, b + .035, z0, z1, frame)
    for i in range(rows + 1):
        z = z0 + (z1 - z0) * i / rows
        f.box(a0, a1, b - .03, b + .03, z - bar / 2, z + bar / 2, frame)


def high_windows(f, spans, z0, z1, glass, post="royal", transom=None):
    for a0, a1 in spans:
        pc.window(f, (a0, a1, z0, z1), panes=1, transoms=(transom,) if transom else (), glass=glass, frame="metal_white", sill=None, depth=.07)


def plant(m, t, s, z, size, seed):
    """Tuft of arching leaves in the planters of the entrance (Aug 2026)."""
    for i in range(15):
        g = i * 2.39996 + seed
        r, h = size * (.55 + .45 * ((i * 7 + seed * 3) % 5) / 4), size * (1.25 - .05 * i)
        c, k = math.cos(g), math.sin(g)
        w = .055 * size + .03
        p = [(0, 0), (.35 * r, .72 * h), (.8 * r, h), (1.15 * r, .72 * h)]
        for (r0, z0), (r1, z1), a, b in zip(p, p[1:], (w * .4, w, w), (w, w, .016)):
            m.double([(t + c * r0 - k * a, s + k * r0 + c * a, z + z0), (t + c * r0 + k * a, s + k * r0 - c * a, z + z0),
                      (t + c * r1 + k * b, s + k * r1 - c * b, z + z1), (t + c * r1 - k * b, s + k * r1 + c * b, z + z1)], "leaf")


def build(ap, b):
    name = b["name"]
    walls, roof, front, inside, walk = (Mesh(f"Terminal_{k}", name) for k in ("walls", "roof", "front", "interior", "walk"))
    E = lambda t, m=walls: pc.Frame(m, (t, 0), (0, -1))
    W = lambda t, m=walls: pc.Frame(m, (t, 0), (0, 1))
    N = lambda s, m=walls: pc.Frame(m, (0, s), (1, 0))
    S = lambda s, m=walls: pc.Frame(m, (0, s), (-1, 0))

    # ================================================================ car park side
    e, d = E(P), E(D)
    # projecting walls: south (window, window, louvres) and north (three windows)
    south = [(1041.65 - 2.25, 1041.65), (1041.65 - 4.75, 1041.65 - 2.5), (1041.65 - 7.25, 1041.65 - 5.0)]
    north = [(1049.35 + 2.5 * i, 1049.35 + 2.5 * i + 2.25) for i in range(3)]
    for a0, a1, spans in ((1034.25, 1041.8, south), (1049.2, 1056.75, north)):
        pc.wall(e, a0, a1, pc.FOUNDATION, 3.42, "split_block", [(x, y, 2.08, 3.27) for x, y in spans], inside="white_block")
        e.box(a0 - .012, a1 + .012, 0, .016, WALK - .05, .44, "royal")
        cut = sorted(x for q in spans for x in q)
        for x, y in zip([a0] + cut[1::2], cut[0::2] + [a1]):
            e.box(x, y, -.01, .022, 2.06, 3.42, "royal")
        e.box(a0 - .02, a1 + .02, -.30, .05, 3.27, 3.92, "royal")
    high_windows(e, south[:2] + north, 2.08, 3.27, "glass_dark")
    x0, x1 = south[2]
    slats(e, x0, x1, 2.10, 3.27, "slat_light", .195, .155, .09)
    e.panel(x0, x1, 2.08, 3.27, -.20, "void")
    # side walls of the entrance and outer ends of the projecting walls
    for s, f in ((-1041.8, N), (-1049.2, S), (-1034.25, S), (-1056.75, N)):
        g = f(s)
        a0, a1 = (P + .02, D) if f is N else (-D, -P - .02)
        pc.wall(g, a0, a1, pc.FOUNDATION, 3.42, "split_block")
        g.box(a0, a1, 0, .016, WALK - .05, .44, "royal")
        g.box(a0, a1, -.05, .04, 3.27, 3.92, "royal")
    # door wall
    for a0, a1 in ((1041.8, -AXIS - 2.25), (-AXIS + 2.25, 1049.2)):
        pc.wall(d, a0, a1, pc.FOUNDATION, 3.42, "split_block", inside="white_block")
        d.box(a0, a1, 0, .016, WALK - .05, .44, "royal")
    for a in (1041.8, 1049.2 - .10):
        d.box(a, a + .10, 0, .10, WALK, 3.42, "royal")
    glazed_door(d, -AXIS - 2.25, -AXIS + 2.25, 3.40, side=1.10, open_=82)
    # curved planters
    for k in (1, -1):
        c = (P - .30, AXIS + k * 2.35)                                         # from the corner of the wall to the side light
        ring, inner = [], []
        for i in range(13):
            g = math.radians(90 * i / 12)
            ring.append((D - (D - P + .02) * math.sin(g) ** .8, AXIS + k * (2.32 + 1.40 * (1 - math.cos(g)) ** .9)))
        for (t0, s0), (t1, s1) in zip(ring, ring[1:]):
            n = (s1 - s0, t0 - t1)
            q = math.hypot(*n) or 1
            n = (n[0] / q * .15 * k, n[1] / q * .15 * k)
            walls.hexa(*[[(x, y, z) for x, y in geom_ccw([(t0, s0), (t1, s1), (t1 - n[0], s1 - n[1]), (t0 - n[0], s0 - n[1])])] for z in (pc.FOUNDATION, .62)],
                       "split_block", "concrete_light")
            walls.hexa(*[[(x, y, z) for x, y in geom_ccw([(t0, s0), (t1, s1), (t1 + n[0] * .12, s1 + n[1] * .12), (t0 + n[0] * .12, s0 + n[1] * .12)])] for z in (WALK - .05, .40)],
                       "royal", "royal")
        walls.flat(ring + [(D + .02, AXIS + k * 3.7), (D + .02, AXIS + k * 2.32)][:2], .54, "soil")
        for i, (t, s, z) in enumerate(((-170.45, 3.3, 1.35), (-170.75, 2.95, .9), (-171.15, 3.35, 1.15), (-170.3, 2.75, .8))):
            plant(walls, t, AXIS + k * s, .5, z, i + (3 if k > 0 else 9))
    # recessed door north of the windows
    glazed_door(d, 1056.95, 1060.25, 3.40, side=.62, sill=.42)
    d.box(1056.75, 1056.95, -.1, .04, WALK, 3.42, "royal")
    # north-east rooms
    ne = [(1060.62, 1063.02, 1.40, 3.30), (1063.27, 1064.90, 2.10, 3.30), (1065.08, 1066.66, 2.10, 3.30)]
    pc.wall(d, 1060.25, 1066.9, pc.FOUNDATION, 3.42, "split_block", ne, inside="white_block")
    pc.window(d, ne[0], panes=1, transoms=(.37,), glass="glass_green", sill=None, depth=.07)
    high_windows(d, [q[:2] for q in ne[1:]], 2.10, 3.30, "glass_dark")
    for a0, a1 in ((1060.25, 1060.60), (1063.04, 1063.25), (1064.92, 1065.06), (1066.68, 1066.92)):
        d.box(a0, a1, -.01, .025, 2.05 if a0 not in (1060.25, 1066.68) else WALK - .05, 3.42, "royal")
    d.box(1060.60, 1066.68, 0, .016, WALK - .05, .44, "royal")
    d.box(1063.2, 1063.75, -.05, .32, .80, 1.18, "light_grey")                                                     # window air conditioner
    d.box(1063.24, 1063.71, .32, .33, .84, 1.14, "grille")
    # recess to the south: louvres, two panes
    pc.wall(d, 1024.9, 1034.25, pc.FOUNDATION, 3.42, "split_block", [(1025.2, 1026.6, 1.95, 3.27), (1027.0, 1034.15, 1.95, 3.27)], inside="white_block")
    d.box(1024.88, 1034.25, 0, .016, WALK - .05, .44, "royal")
    d.panel(1027.9, 1034.15, 1.95, 3.27, -.2, "void")
    slats(d, 1027.92, 1034.15, 1.97, 3.27, "slat_light", .195, .155, .09)
    high_windows(d, [(1025.2, 1026.6), (1027.0, 1027.9)], 1.95, 3.27, "glass_dark")
    for a0, a1 in ((1024.88, 1025.2), (1026.6, 1027.0)):
        d.box(a0, a1, -.01, .03, WALK - .05, 3.42, "royal")
    # blue beam over the door wall and all the recesses, louvres up to the roof
    top = under(D) + .03
    d.box(1024.86, 1066.94, -.28, .035, 3.40, 3.94, "royal_dark")
    for a0, a1 in zip((1024.9, 1034.3, 1041.8, 1049.2, 1058.0), (1034.3, 1041.8, 1049.2, 1058.0, 1066.9)):
        slats(d, a0, a1, 3.96, top, "slat_dark", .2, .155, .10)
        d.box(a1 - .10, a1 + .10, -.22, -.02, 3.9, top + .02, "royal_dark")
    # setback at the south end: plain wall with a door behind a gate of bars (Aug 2026)
    g = S(SOUTH_E)
    pc.wall(g, 166.2, -D, pc.FOUNDATION, 3.9, "plaster_cream")
    g = E(-166.2)
    pc.wall(g, 1019.8, 1024.9, pc.FOUNDATION, 5.4, "plaster_cream", [(1021.0, 1021.9, FL, 2.3)])
    pc.door(g.at(0, 0, FL), 1021.0, 1021.9, 2.14, 1, "teal_door")
    g = E(-169.6)
    bars(g, 1020.0, 1024.9, WALK, 2.15, "metal_dark")

    # ================================================================ fascia with the name
    f = E(-174.15, front)
    a0, a1 = 1032.0, 1059.5
    f.box(a0, a1, -.10, 0, 3.28, 3.80, "royal")
    f.box(a0 - .02, a1 + .02, -.12, .035, 3.80, 4.34, "royal_light")
    for a in (a0, a1 - .10):
        f.box(a, a + .10, -2.35 if a < 1056 else -4.2, -.10, 3.45, 4.32, "royal")
    f.box(a0, a1, -4.15, -.05, 4.26, 4.32, "roof_zinc")                                                               # top sheet up to the door wall
    f.box(a0 + .1, a1 - .1, -2.4, -.09, 3.80, 3.86, "royal_dark")                                                     # underside beside the porch
    for a in (-AXIS - 3.55, -AXIS + 3.45):                                                                            # porch: white ceiling at the bottom of the fascia
        f.box(a, a + .10, -2.4, .02, 3.22, 3.84, "royal")
    f.box(-AXIS - 3.5, -AXIS + 3.5, -2.36, -.09, 3.30, 3.34, "ceiling")
    f.box(-AXIS - 3.68, -AXIS + 3.68, -4.2, -2.35, 3.30, 3.34, "ceiling")
    f.box(1056.75, a1 - .1, -4.2, -2.35, 3.80, 3.86, "royal_dark")
    for a, y in ((-2.2, -1.5), (0, -1.5), (2.2, -1.5), (-1.1, -3.0), (1.1, -3.0)):
        pc.strip_light(f, -AXIS + a, y, 3.30, 1.25)
    front.text("AEROPUERTO GOLFO DE MORROSQUILLO - TOLU", .46, (-174.165, AXIS - .05, 3.53), (-1, 0), "ink_white", .03, stretch=.645)

    # ================================================================ north gable
    n = N(NORTH)
    holes = [(-169.45, -167.0, 2.10, 3.32), (-165.4, -162.85, 1.0, 3.42), (-162.4, -159.8, 1.0, 3.42)]
    pc.wall(n, D, -159.05, pc.FOUNDATION, 3.95, "split_block", holes, inside="white_block")
    pc.wall(n, -159.05, B - .28, pc.FOUNDATION, .98, "split_block")
    n.box(-159.1, B - .28, -.25, .03, .96, 1.05, "concrete_light")
    n.box(D, B - .25, 0, .016, WALK - .08, .44, "royal")
    high_windows(n, [holes[0][:2]], 2.10, 3.32, "glass_dark")
    for h in holes[1:]:
        pc.window(n, h, panes=2, transoms=(.5,), glass="glass", sill=None, depth=.07)
        n.panel(h[0] + .03, h[1] - .03, h[2], h[3], -.30, "curtain_blue")
    n.box(-162.85, -162.4, -.05, .05, WALK, 3.95, "royal_light")
    for a in (D - .02, D + .45):
        n.box(D - .02, D + .22, -.02, .03, WALK - .05, 3.95, "royal")
    bars(n, -158.95, B - .30, 1.05, 3.42, "metal_white", rails=False)
    n.box(D - .04, B + .30, -.30, .05, 3.42, 4.02, "royal")
    step = 1.6
    cuts = [D + .05, -166.5, -163.0, -159.5, B + .1]
    for x0, x1 in zip(cuts, cuts[1:]):
        slats(n, x0, x1, 4.05, lambda a: under(a) + .02, "slat_dark", .235, .175, .10)
        n.box(x1 - .08, x1 + .08, -.25, -.04, 3.9, under(min(x1, -153.5)) + .03, "royal_dark")
    # ================================================================ south gable of the wide roof, narrow part
    g = S(SOUTH)
    g.box(169.38, 169.97, -.22, .02, 3.9, under(-169.95) + .03, "royal_dark")
    for x0, x1 in ((155.0, 157.9),):
        slats(g, x0, x1, 3.95, lambda a: under(-a) + .02, "slat_dark", .235, .175, .10)
    pc.wall(g, 154.9, 157.95, pc.FOUNDATION, 3.9, "split_block", inside="white_block")
    pc.wall(g, 169.38, 169.6, pc.FOUNDATION, 3.9, "split_block")
    low = lambda t: under(t, .30)
    east, west, back = E(-169.4), W(-157.8), S(END)
    pc.wall(east, 1006.4, 1020.0, pc.FOUNDATION, 1.95, "split_block", inside="white_block")
    pc.wall(west, -1020.0, -1006.4, pc.FOUNDATION, 3.75, "split_block", [(-1019.2, -1017.4, FL, 2.4), (-1011.2, -1007.4, .95, 3.3)], inside="white_block")
    pc.wall(back, 157.8, 169.4, pc.FOUNDATION, 3.75, "split_block", [(160.2, 163.0, 1.95, 3.2)], inside="white_block")
    pc.door(west.at(0, 0, FL), -1019.2, -1017.4, 2.24, 2, "aluminium", glass="glass")
    grid(west, -1011.2, -1007.4, .95, 3.3, 3, 2)
    high_windows(back, [(160.2, 163.0)], 1.95, 3.2, "glass_dark")
    east.box(1006.4, 1020.0, -.24, .03, 3.40, 3.80, "royal_dark")
    slats(east, 1006.6, 1020.0, 1.97, 3.40, "slat_light", .195, .155, .09)
    east.panel(1006.6, 1019.9, 1.95, 3.40, -.23, "void")
    slats(east, 1006.6, 1020.0, 3.82, low(-169.4), "slat_dark", .2, .155, .10)
    west.box(-1020.0, -1006.4, -.24, .03, 3.70, 4.30, "royal")
    slats(west, -1020.0, -1006.6, 4.32, low(-157.8), "slat_dark", .235, .175, .10)
    back.box(157.8, 169.4, -.24, .03, 3.70, 4.10, "royal")
    slats(back, 157.9, 169.3, 4.12, lambda a: low(-a) + .02, "slat_dark", .235, .175, .10)
    for t, s in ((-169.3, -1006.5), (-157.9, -1006.5), (-169.3, -1013.2), (-157.9, -1013.2)):
        walls.box(t - .15, t + .15, s - .15, s + .15, pc.FOUNDATION, low(max(t, -169.4)) + .03, "royal")

    # ================================================================ apron side
    for s in (NORTH + .27, *COLS):
        walls.box(B - .27, B + .27, s - .27, s + .27, pc.FOUNDATION, 5.72, "royal")
        walls.box(B - .16, B + .16, s - .16, s + .16, 5.70, under(B) + .03, "royal_dark")
    w = W(B)
    w.box(NORTH, SOUTH, -.10, .30, 3.72, 4.12, "royal_light")
    w.box(NORTH, SOUTH, -.08, .27, 4.12, 5.72, "royal")
    ends = (NORTH, *COLS, SOUTH)
    for x0, x1 in zip(ends, ends[1:]):
        slats(w, x0, x1, 5.76, under(B) + .02, "slat_dark", .235, .175, .10)
    # terrace at the north end: low wall, open above
    pc.wall(w, NORTH + .5, COLS[0] - .27, pc.FOUNDATION, .52, "split_block")
    w.box(NORTH + .5, COLS[0] - .27, -.25, .03, .50, .58, "royal")
    # arrivals: window wall 5 x 3 and door
    x0, x1 = COLS[0] + .27, COLS[1] - .27
    j = x1 - 2.05
    pc.wall(w, x0, j, pc.FOUNDATION, .74, "split_block", inside="white_block")
    w.box(x0, j, 0, .016, .02, .34, "royal")
    grid(w, x0, j, .74, 3.72, 5, 3)
    grid(w, j, x1, 2.62, 3.72, 1, 1)
    pc.door(w.at(0, 0, FL), j + .03, x1 - .02, 2.46, 2, "metal_white", glass="glass")
    # baggage room, set back: dark door frame, block wall with three windows
    v = W(B - 1.0)
    x0, x1 = COLS[1] + .27, COLS[2] - .27
    spans = [(x0 + 1.85 + 2.12 * i, x0 + 1.85 + 2.12 * i + 1.88) for i in range(3)]
    pc.wall(v, x0 + 1.55, x1, pc.FOUNDATION, 3.75, "split_block_grey", [(p, q, 2.08, 3.60) for p, q in spans], inside="white_block")
    v.box(x0 + 1.55, x1, 0, .016, .02, .34, "royal")
    high_windows(v, spans, 2.08, 3.60, "glass_dark", transom=.34)
    grid(v, x0, x0 + 1.55, 2.30, 3.72, 2, 1, glass="glass_dark", frame="metal_dark")
    v.box(x0, x0 + .06, -.13, -.05, FL, 2.3, "metal_dark"), v.box(x0 + 1.49, x0 + 1.55, -.13, -.05, FL, 2.3, "metal_dark")
    for s, f in ((COLS[1] + .27, S), (COLS[2] - .27, N)):
        g = f(s)
        a0, a1 = sorted((B - 1.0, B)) if f is N else (-B, -B + 1.0)
        pc.wall(g, a0, a1, pc.FOUNDATION, 3.75, "split_block")
    # departure lounge: glass doors and panes
    x0, x1 = COLS[2] + .27, COLS[3] - .27
    pc.door(w.at(0, 0, FL), x0, x0 + 2.4, 2.46, 2, "metal_white", glass="glass")
    grid(w, x0, x0 + 2.4, 2.62, 3.72, 2, 1)
    pc.wall(w, x0 + 2.4, x1, pc.FOUNDATION, .74, "split_block", inside="white_block")
    w.box(x0 + 2.4, x1, 0, .016, .02, .34, "royal")
    grid(w, x0 + 2.4, x1, .74, 3.72, 4, 3)
    x0, x1 = COLS[3] + .27, COLS[4] - .27
    pc.door(w.at(0, 0, FL), x0, x0 + 1.95, 2.46, 2, "metal_white", glass="glass")
    grid(w, x0, x0 + 1.95, 2.62, 3.72, 2, 1)
    pc.wall(w, x0 + 1.95, x1, pc.FOUNDATION, 3.75, "split_block", [(x0 + 2.0, x0 + 3.7, .74, 3.68)], inside="white_block")
    w.box(x0 + 1.95, x1, 0, .016, .02, .34, "royal")
    grid(w, x0 + 2.0, x0 + 3.7, .74, 3.68, 2, 3)
    pc.wall(w, COLS[4] + .27, SOUTH, pc.FOUNDATION, 3.75, "split_block", inside="white_block")

    # ================================================================ roof
    r = S(0.0, roof)                                                                         # a = -t is no use here: the profile runs along t, so take a frame along s
    r = W(0.0, roof)
    pc.roof_sheet(r, -1067.4, -1019.5, ROOF, SLAB, "roof_white", "ceiling_sheet", "royal", pitch=.5)
    part = [(-171.0, under(-171.0, .30) + SLAB)] + [(t, z - .30) for t, z in ROOF if -171 < t < -156.7] + [(-156.7, under(-156.7, .30) + SLAB)]
    pc.roof_sheet(r, -1019.7, -1005.2, part, SLAB, "roof_white", "ceiling_sheet", "royal", pitch=.5)
    for prof, s0, s1, drop in ((ROOF, -1067.3, -1019.6, 0), (part, -1019.6, -1005.3, 0)):
        n_ = max(2, round((s1 - s0) / 4.3))
        for i in range(n_ + 1):                                                              # rafters, seen from inside and under the eaves
            s = s0 + .06 + (s1 - s0 - .12) * i / n_
            for (t0, z0), (t1, z1) in zip(prof, prof[1:]):
                q = [(t0, z0 - SLAB - .20), (t1, z1 - SLAB - .20), (t1, z1 - SLAB + .02), (t0, z0 - SLAB + .02)]
                roof.face([(q[0][0], s - .05, q[0][1]), (q[1][0], s - .05, q[1][1]), (q[2][0], s - .05, q[2][1]), (q[3][0], s - .05, q[3][1])], "royal_dark")
                roof.face([(q[1][0], s + .05, q[1][1]), (q[0][0], s + .05, q[0][1]), (q[3][0], s + .05, q[3][1]), (q[2][0], s + .05, q[2][1])], "royal_dark")
                roof.face([(q[0][0], s + .05, q[0][1]), (q[1][0], s + .05, q[1][1]), (q[1][0], s - .05, q[1][1]), (q[0][0], s - .05, q[0][1])], "royal_dark")
        for t, z in prof:                                                                    # purlins
            e_ = .05 if t < -160 else -.05
            roof.box(min(max(t, prof[0][0] + .06), prof[-1][0] - .06) - .04, min(max(t, prof[0][0] + .06), prof[-1][0] - .06) + .04, s0, s1, z - SLAB - .13, z - SLAB + .01, "royal_dark")
    # west edge: blue fascia; east edge: thin gutter
    roof.box(-153.44, -153.32, -1067.45, -1019.45, 7.18, 7.54, "royal")
    roof.box(-173.62, -173.48, -1067.4, -1019.5, 4.62, 4.80, "slat_dark")
    for s in (-1041.2, -1051.0):
        pc.flood_light(E(-173.2, roof), -s, 5.10, b=0)
        roof.box(-173.24, -173.10, s - .05, s + .05, 4.78, 5.14, "dark_grey")
    roof.pipe([(-171.0, -1049.2, 5.2), (-171.0, -1049.2, 7.4)], .035, "metal_grey")
    roof.pipe([(-171.0, -1049.2, 7.4), (-171.0, -1049.2, 8.7)], .012, "metal_dark")

    # ================================================================ annex on the apron side: blue frame with a light sheet
    # measured on the frame of 13:24 (February 2024): eave 4.87 at the apron, 8 % of slope up to the terminal, posts of .34 every 3.94 m; the fire truck of 3.7 m stands under it
    top = lambda t: 4.87 + .08 * (-142.44 - t)
    rows = (-1007.35, -1015.8)
    for t in (-154.7, -150.77, -146.83, -142.89):
        for s in rows:
            roof.box(t - .17, t + .17, s - .17, s + .17, pc.FOUNDATION, top(t) - .30, "royal")
    for s in rows:
        q = [(t, top(t) - d) for t, d in ((-156.05, .32), (-142.52, .32), (-142.52, .13), (-156.05, .13))]
        for e, sg in ((-.07, -1), (.07, 1)):
            f_ = [(t, s + e, z) for t, z in q]
            roof.face(f_ if sg < 0 else f_[::-1], "royal")
        roof.face([(q[0][0], s + .07, q[0][1]), (q[1][0], s + .07, q[1][1]), (q[1][0], s - .07, q[1][1]), (q[0][0], s - .07, q[0][1])], "royal")
        for t, z0, z1 in ((-156.05, q[0][1], q[3][1]), (-142.52, q[1][1], q[2][1])):
            roof.box(t - .02, t + .02, s - .07, s + .07, z0, z1, "royal")
    for i in range(9):
        t = -155.95 + 13.36 * i / 8
        roof.box(t - .045, t + .045, -1016.2, -1007.1, top(t) - .16, top(t) - .05, "royal")
    pc.roof_sheet(W(0.0, roof), -1016.3, -1007.0, [(-156.1, top(-156.1)), (-142.44, top(-142.44))], .05, "roof_blue_light", "roof_blue_light", "royal", ribs=False)

    interior(ap, inside, E, W, N, S)
    outside(walk, W)
    for m in (walls, roof, front, inside, walk):
        m.done(30)


def geom_ccw(q):
    from aptkit import geom
    return geom.ccw(q)


def bars(f, a0, a1, z0, z1, mat, pitch=.13, rails=True):
    n = round((a1 - a0) / pitch)
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        f.box(a - .022, a + .022, -.12, -.076, z0, z1, mat)
    if rails:
        for z in (z0 + .12, z1 - .12):
            f.box(a0, a1, -.125, -.07, z, z + .05, mat)
        for a in (a0, a1):
            f.box(a - .04, a + .04, -.14, -.06, -.3, z1 + .05, mat)


def interior(ap, m, E, W, N, S):
    """What the photos of 2024 and January 2025 show from the hall: terrazzo, white block, yellow check-in wall, blue frames, black seats."""
    I = lambda f, t: f(t, m)
    plan = [(-169.75, -1066.7), (-155.2, -1066.7), (-155.2, -1020.2), (-158.0, -1020.2), (-158.0, -1006.6), (-169.2, -1006.6), (-169.2, -1019.8),
            (-166.0, -1019.8), (-166.0, -1024.7), (-169.75, -1024.7), (-169.75, -1034.4), (-171.6, -1034.4), (-171.6, -1041.6), (-169.75, -1041.6),
            (-169.75, -1049.4), (-171.6, -1049.4), (-171.6, -1056.6), (-169.75, -1056.6)]
    m.prism(plan, -.25, FL, "concrete", "terrazzo")
    # frames of the structure
    for s in COLS:
        for t in (-169.6, -162.0):
            m.box(t - .17, t + .17, s - .17, s + .17, FL - .02, under(t) + .03, "royal_dark")
        m.box(-169.7, B - .2, s - .10, s + .10, 3.45, 3.85, "royal_dark")
    for t in (-162.0,):
        m.box(t - .10, t + .10, -1060.0, -1021.4, 3.45, 3.85, "royal_dark")
    # rooms of the east side
    e = W(-168.4, m)
    for s0, s1 in ((-1056.5, -1049.3), (-1041.7, -1034.4)):
        pc.wall(e, s0, s1, FL, 3.45, "white_block", [(s0 + .5, s0 + 1.45, FL, 2.4), (s0 + 1.7, s1 - .4, .95, 2.9)], .12)
        grid(e, s0 + 1.7, s1 - .4, .95, 2.9, 3, 1, b=-.06, glass="glass_green", frame="light_grey")
        pc.door(e.at(0, 0, FL), s0 + .5, s0 + 1.45, 2.24, 1, "light_grey", glass="glass", depth=.05)
        for s in (s0, s1):
            m.box(-169.8, -168.4, s - .06, s + .06, FL, 3.45, "white_block")
    pc.sign_board(e, -1040.2, 2.95, 1.7, .5, "MULTIBANK", .24, "yellow", "ink_blue", b=.02)
    # north rooms and the end wall of the hall
    g = S(-1060.25, m)
    pc.wall(g, 162.0, 169.75, FL, 3.45, "white_block", [(163.0, 164.0, FL, 2.4), (164.8, 166.6, .95, 2.4)], .12)
    grid(g, 164.8, 166.6, .95, 2.4, 2, 1, b=-.06, glass="glass_blue", frame="light_grey")
    pc.door(g.at(0, 0, FL), 163.0, 164.0, 2.24, 1, "dark_grey", glass="glass", depth=.05)
    m.box(-162.06, -161.94, -1066.7, -1060.2, FL, 3.45, "white_block")
    m.box(-159.2, -159.05, -1066.7, -1055.9, FL, 3.6, "split_block")                                                # back of the terrace
    # check-in: yellow wall, two desks, names of the airlines
    c = E(-161.3, m)
    pc.wall(c, 1038.8, 1047.0, FL, 3.45, "wall_yellow", [(1039.9, 1040.8, FL, 2.3), (1042.6, 1043.5, FL, 2.3)], .14)
    for a in (1039.9, 1042.6):
        pc.door(c.at(0, 0, FL), a, a + .9, 2.14, 1, "dark_grey", glass="glass_dark", depth=.05)
    c.box(1040.0, 1041.5, -.02, .03, 2.42, 2.98, "white")
    c.art(logo("clic"), .70, 1040.75, 2.70, .04)
    c.box(1043.9, 1046.1, -.02, .03, 2.42, 3.05, "white")
    c.art(logo("satena"), 1.95, 1045.0, 2.735, .04)
    for a in (1039.2, 1044.0):
        pc.counter(c.at(0, 0, FL), a, 2.6, 1.9, belt=False, mat="light_grey")
    pc.queue(c.at(0, 0, FL), [(1039.0, 5.4), (1040.6, 5.4), (1042.2, 5.4), None, (1044.2, 5.4), (1045.8, 5.4)], "black")
    # arrivals (north) and departures (south): glass partitions with the blue and yellow signs
    p = E(-162.0, m)
    for s0, s1, words in ((1047.3, 1055.6, "LLEGADA DE PASAJEROS"), (1030.2, 1038.4, "SALIDA DE PASAJEROS")):
        k = s0 + 3.2
        pc.wall(p, s0, s1, FL, 3.45, "wall_yellow", [(s0 + .4, k - .1, .95, 3.3), (k, k + 1.9, FL, 3.3), (k + 2.0, s1 - .4, .95, 3.3)], .12)
        grid(p, s0 + .4, k - .1, .95, 3.3, 2, 2, b=-.06, frame="light_grey")
        grid(p, k + 2.0, s1 - .4, .95, 3.3, 2, 2, b=-.06, frame="light_grey")
        grid(p, k, k + 1.9, 2.6, 3.3, 1, 1, b=-.06, frame="light_grey")
        pc.door(p.at(0, 0, FL), k, k + 1.9, 2.44, 2, "light_grey", glass="glass", depth=.05)
        p.box(k - .25, k + 2.15, .0, .06, 2.86, 3.42, "royal_dark")
        p.box(k - .25, k + 2.15, .0, .063, 2.70, 2.86, "yellow")
        p.text(words, .17, k + .95, 3.18, "ink_white", .066)
    for s in (-1047.1, -1038.6):
        m.box(-161.9, B - .3, s - .07, s + .07, FL, 3.45, "white_block")
    m.box(-162.06, -161.94, -1030.0, -1021.4, FL, 3.45, "white_block")
    m.box(-169.7, B - .3, -1021.46, -1021.34, FL, 3.45, "white_block")
    # seats
    hall = E(-166.6, m).at(0, 0, FL)
    for a in (1022.6, 1026.2, 1030.4, 1034.2):
        pc.seats(E(-164.0, m).at(0, 0, FL), a, 0, 5, "rubber", back_to_back=True)
    lounge = W(-159.8, m).at(0, 0, FL)
    for a in (-1037.6, -1033.9, -1029.3, -1025.6):
        for y in (0, 1.9):
            pc.seats(lounge, a, y, 5, "rubber")
    pc.seats(W(-160.6, m).at(0, 0, FL), -1055.0, 0, 5, "rubber")
    pc.counter(N(-1055.2, m).at(0, 0, FL), -168.0, 4.6, 1.6, belt=False, mat="wood")
    # lamps hang from the beams
    for s in (-1062.5, -1057.6, -1051.4, -1045.5, -1042.0, -1034.3, -1025.8):
        for t in (-166.0, -158.6):
            pc.strip_light(W(t, m), s, 0, 3.42, 1.25)
            for k in (-.5, .5):
                m.tube((t, s + k, 3.42), (t, s + k, under(t) + .02), .008, "steel", 4)
    for t in (-164.5, -160.5):
        pc.strip_light(W(t, m), -1013.2, 0, 3.3, 1.25)
        for k in (-.5, .5):
            m.tube((t, -1013.2 + k, 3.3), (t, -1013.2 + k, under(t, .30) + .02), .008, "steel", 4)


def outside(m, W):
    """Pavement of the car park side with its yellow kerb and blue ramp, and the strip along the apron side."""
    ramp = (AXIS - 1.75, AXIS + .95)
    for s0, s1, s2 in ((-1070.4, ramp[0], ramp[0]), (ramp[1], -1033.6, -1009.0)):                       # lawn and palms south of -1033.6
        m.prism([(-174.85, s0), (-169.5, s0), (-169.5, s1), (-174.85, s1)], -.3, WALK, "concrete_walk")
        m.prism([(-175.12, s0), (-174.85, s0), (-174.85, s2), (-175.12, s2)], -.3, WALK + .005, "kerb_yellow")
    m.prism([(-173.6, ramp[0]), (-169.5, ramp[0]), (-169.5, ramp[1]), (-173.6, ramp[1])], -.3, WALK, "concrete_walk")
    for k0, k1, mat in ((ramp[0] + .3, ramp[1] - .3, "ramp_blue"),):
        m.face([(-175.12, k0, .02), (-173.6, k0, WALK), (-173.6, k1, WALK), (-175.12, k1, .02)][::1], mat)
    m.face([(-175.12, ramp[0] + .3, .02), (-175.12, ramp[0], WALK), (-173.6, ramp[0], WALK), (-173.6, ramp[0] + .3, WALK)][::-1], "kerb_yellow")
    m.face([(-175.12, ramp[1] - .3, .02), (-175.12, ramp[1], WALK), (-173.6, ramp[1], WALK), (-173.6, ramp[1] - .3, WALK)], "kerb_yellow")
    m.face([(-175.12, ramp[0] + .3, -.2), (-175.12, ramp[0] + .3, .02), (-175.12, ramp[1] - .3, .02), (-175.12, ramp[1] - .3, -.2)][::1], "ramp_blue")
    # apron side
    m.prism([(-157.6, -1019.9), (-152.7, -1019.9), (-152.7, -1067.2), (-155.3, -1067.2), (-155.3, -1048), (-157.0, -1048), (-157.0, -1038), (-155.3, -1038), (-155.3, -1022), (-157.6, -1022)],
            -.3, .10, "concrete_walk")
    f = W(-152.0, m)
    pc.bin_(W(-172.4, m).at(0, 0, WALK), -1049.9, 0, "black")
