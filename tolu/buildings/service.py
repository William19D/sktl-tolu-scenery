"""Small constructions around the terminal of SKTL. Plans from the satellite, heights and openings from Street View of April 2014;
the guard hut from a video of August 2026 and the glazed kiosk from a photo of October 2022. See research/evidence.md."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh


def build(ap, b):
    m = Mesh(b["name"] + "_body", b["name"])
    globals()[b["name"].lower()](m)
    m.done(30)


def oriented(m, p, q):
    """Frame of a front seen from outside: p left end, q right end."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    return pc.Frame(m, p, ((q[0] - p[0]) / d, (q[1] - p[1]) / d), length=d), d


def shell(f, w, depth, eave, mat, front=(), right=(), back=(), left=(), inside="white_block", gable=None, thick=.18):
    """Four walls around a = 0..w, b = 0..-depth. gable = height of the ridge (parallel to the front): the two ends get their triangle."""
    pc.wall(f, 0, w, pc.FOUNDATION, eave, mat, list(front), thick, inside)
    pc.wall(f.at(w, 0, 0, 90), 0, depth, pc.FOUNDATION, eave, mat, list(right), thick, inside)
    pc.wall(f.at(w, -depth, 0, 180), 0, w, pc.FOUNDATION, eave, mat, list(back), thick, inside)
    pc.wall(f.at(0, -depth, 0, -90), 0, depth, pc.FOUNDATION, eave, mat, list(left), thick, inside)
    if gable:
        for a0, a1 in ((0, thick), (w - thick, w)):
            f.extrude([(0, eave - .01), (-depth, eave - .01), (-depth / 2, gable)], a0, a1, mat)


def gable_roof(f, w, depth, eave, ridge, over, side, mat, soffit="dark_brown", edge=None, thick=.10):
    k = (ridge - eave) / (depth / 2)
    pc.roof_sheet(f, -side, w + side, [(over, eave - k * over + thick), (-depth / 2, ridge + thick), (-depth - over, eave - k * over + thick)], thick, mat, soffit, edge or mat, pitch=.24)


def hip_roof(f, w, depth, eave, ridge, over, mat, soffit="soffit"):
    a0, a1, b0, b1, r = -over, w + over, -depth - over, over, depth / 2 + over
    p = [(a0, b1, eave), (a1, b1, eave), (a1, b0, eave), (a0, b0, eave)]
    c, d = (a0 + r, -depth / 2, ridge), (a1 - r, -depth / 2, ridge)
    if w < depth:
        r = w / 2 + over
        c, d = (w / 2, b1 - r, ridge), (w / 2, b0 + r, ridge)
        faces = ([p[0], p[1], c], [p[1], p[2], d, c], [p[2], p[3], d], [p[3], p[0], c, d])
    else:
        faces = ([p[0], p[1], d, c], [p[1], p[2], d], [p[2], p[3], c, d], [p[3], p[0], c])
    for q in faces:
        f.face(q, mat)
    f.face([(x, y, eave - .10) for x, y, _ in p][::-1], soffit)
    for q, r_ in zip(p, p[1:] + p[:1]):
        f.face([(q[0], q[1], eave - .10), (r_[0], r_[1], eave - .10), r_, q], "metal_white")
    f.box(0.1, w - .1, -depth + .1, -.1, eave - .3, eave - .05, "concrete")


def subestacion(m):
    """Blue substation: tile roof, white gutter, two pairs of dark louvred doors, window in the east end, concrete apron."""
    f, _ = oriented(m, (-159.75, -1093.45), (-168.15, -1090.28))
    w, d, eave, ridge = 8.98, 5.2, 3.02, 4.35
    doors = [(.75, 2.60, .12, 2.18), (6.35, 8.20, .12, 2.18)]
    shell(f, w, d, eave, "wall_blue", doors, right=[(1.7, 2.7, 1.2, 2.15)], gable=ridge)
    for a0, a1, _, _ in doors:
        pc.door(f, a0, a1, 2.18, 2, "dark_brown", depth=.08)
        mid = (a0 + a1) / 2
        for x0, x1 in ((a0 + .12, mid - .08), (mid + .08, a1 - .12)):
            pc.louvre(f.at(0, -.03), (x0, x1, .32, 1.02), "dark_brown", .02, .09)
            pc.louvre(f.at(0, -.03), (x0, x1, 1.12, 2.02), "dark_brown", .02, .09)
        f.box(a0 + .30, a0 + .62, -.05, .005, 1.50, 1.80, "white")
        f.box(a0 + .36, a0 + .56, -.05, .009, 1.56, 1.74, "hazard_yellow")
    pc.window(f.at(w, 0, 0, 90), (1.7, 2.7, 1.2, 2.15), 2, frame="dark_brown", sill=None)
    f.box(-.6, w + .6, -d - .6, .75, -.3, .10, "concrete")
    gable_roof(f, w, d, eave, ridge, .55, .45, "clay_tile")
    pc.gutter(f, -.42, w + .42, .60, eave - .26, size=.14)
    pc.downpipe(f, w - .12, eave - .15)
    f.box(w - .16, w - .08, .02, .66, eave - .27, eave - .19, "metal_white")
    pc.wall_light(f, 4.5, 2.55)


def caseta_blanca(m):
    """Small plant room: blue walls, white slab, two dark doors to the road."""
    f, w = oriented(m, (-150.95, -1091.2), (-155.35, -1091.75))
    doors = [(.55, 1.45, .10, 2.05), (2.95, 3.85, .10, 2.05)]
    shell(f, w, 5.2, 2.5, "wall_blue", doors)
    g = f.at(0, -5.2, 0, -90)                                                  # notice on the wall that looks at the apron; its text cannot be read in the video
    g.box(.35, .97, -.005, .03, .95, 1.80, "white")
    for i in range(5):
        g.box(.42, .90 - .08 * (i % 2), .028, .034, 1.62 - .13 * i, 1.67 - .13 * i, "ink_blue")
    for a0, a1, _, _ in doors:
        pc.door(f, a0, a1, 2.05, 1, "dark_brown")
    f.box(-.35, w + .35, -5.55, .45, 2.48, 2.66, "white", "concrete_old")
    f.box(-.4, w + .4, -5.6, .7, -.3, .09, "concrete")


def porteria(m):
    """Long block house with a hipped sheet roof, open passage to the road and a low wall with white rails."""
    f, w = oriented(m, (-193.55, -1090.45), (-193.65, -1078.55))
    wins = [(1.0, 2.6, 1.0, 2.1), (4.9, 6.5, 1.0, 2.1), (8.8, 10.4, 1.0, 2.1)]
    shell(f, w, 3.2, 2.52, "split_block", [*wins, (3.2, 4.1, .1, 2.1), (7.2, 8.1, .1, 2.1)])
    for o in wins:
        pc.window(f, o, 2, sill="concrete_light")
    for a0 in (3.2, 7.2):
        pc.door(f, a0, a0 + .9, 2.1, 1, "metal_white")
    f.box(-.3, w + .3, -3.5, .7, -.3, .09, "concrete")
    hip_roof(f, w, 3.2, 2.50, 3.55, .55, "pale_sheet")
    pc.ac_unit(f, 11.2, .32, 1.7, .8, .32, .55, 1)
    f.box(10.9, 11.5, .0, .5, 1.62, 1.72, "metal_grey")
    # low wall with white rails and mesh in front
    g = f.at(-.2, 3.1)
    g.box(0, w + .4, -.08, .08, -.4, .55, "concrete_old")
    n = 5
    for i in range(n + 1):
        a = (w + .4) * i / n
        g.tube((a, 0, .5), (a, 0, 1.75), .035, "metal_white", 8)
    for z in (.62, 1.72):
        g.tube((0, 0, z), (w + .4, 0, z), .03, "metal_white", 8)
    g.sheet([(0, 0, .62), (w + .4, 0, .62), (w + .4, 0, 1.72), (0, 0, 1.72)], "chainlink")


def casa_norte(m):
    """House seen only from above: old grey roof. Built simply."""
    f, w = oriented(m, (-206.6, -1094.6), (-206.1, -1084.3))
    wins = [(1.2, 2.4, 1.0, 2.1), (7.4, 8.6, 1.0, 2.1)]
    shell(f, w, 7.4, 2.5, "cream_wall", [*wins, (4.4, 5.35, .1, 2.15)], right=[(3.0, 4.2, 1.0, 2.1)])
    for o in wins:
        pc.window(f, o, 2)
    pc.window(f.at(w, 0, 0, 90), (3.0, 4.2, 1.0, 2.1), 2)
    pc.door(f, 4.4, 5.35, 2.15, 1, "wood")
    pc.roof_sheet(f, -.4, w + .4, [(.5, 2.62), (-7.9, 3.25)], .08, "old_sheet", "dark_brown", "old_sheet")
    f.box(0, w, -7.4, -7.2, 2.4, 3.15, "cream_wall")
    for a0, a1 in ((0, .18), (w - .18, w)):
        f.extrude([(0, 2.45), (-7.4, 2.45), (-7.4, 3.13), (0, 2.57)], a0, a1, "cream_wall")
    f.box(-.4, w + .4, -7.8, .8, -.3, .08, "concrete_old")


def casa_sur(m):
    """House among the trees south-east of the terminal: cream walls and two tanks in 2014, red roof on the satellite."""
    f, w = oriented(m, (-184.9, -1020.4), (-193.2, -1015.4))
    f = f.at(0, 0)
    wins = [(5.2, 6.4, 1.0, 2.1), (7.4, 8.6, 1.0, 2.1)]
    shell(f, w, 4.4, 2.75, "cream_wall", [*wins, (3.4, 4.3, .1, 2.1)], gable=3.75)
    for o in wins:
        pc.window(f, o, 2)
    pc.door(f, 3.4, 4.3, 2.1, 1, "dark_brown")
    gable_roof(f, w, 4.4, 2.75, 3.75, .5, .4, "house_red")
    f.box(-.4, w + .4, -4.8, .8, -.3, .08, "concrete_old")


def caseta_plataforma(m):
    """Glazed kiosk beside the apron: blue skirt, white posts and band, front corner cut (photo of October 2022)."""
    line = [(-152.0, -992.9), (-152.0, -998.0), (-148.9, -998.0), (-147.7, -996.6), (-147.7, -992.9)]
    from aptkit import geom
    line = geom.ccw(line)
    m.prism(line, pc.FOUNDATION, .12, "concrete", "terrazzo")
    top = geom.ccw([(-152.2, -992.7), (-152.2, -998.2), (-148.8, -998.2), (-147.5, -996.7), (-147.5, -992.7)])
    m.prism(top, 2.20, 2.85, "white", "roof_membrane", "white")
    for p, q in zip(line, line[1:] + line[:1]):
        f, w = oriented(m, p, q)
        out = f.at(0, 0)
        inside = geom.inside((f_mid := (p[0] + (q[0] - p[0]) / 2 + (q[1] - p[1]) / w * .2, p[1] + (q[1] - p[1]) / 2 - (q[0] - p[0]) / w * .2)), line)
        if inside:                                                     # Frame looks outwards when the front is walked left to right from outside
            f, w = oriented(m, q, p)
        north = abs(p[1] + 992.9) < .1 and abs(q[1] + 992.9) < .1
        n = max(1, round(w / 1.25))
        for i in range(n + 1):
            a = w * i / n
            f.box(max(0, a - .05), min(w, a + .05), -.10, .01, .1, 2.30, "white")
        for i in range(n):
            a0, a1 = w * i / n + .04, w * (i + 1) / n - .04
            if north and i == 0:
                pc.door(f.at(0, 0, .12), a0, a1, 2.05, 1, "royal", glass="glass_dark", depth=.05)
                continue
            f.box(a0, a1, -.09, -.01, .1, .92, "royal")
            f.box(a0, a1, -.11, .015, .90, .97, "white")
            f.sheet([(a0, -.05, .95), (a1, -.05, .95), (a1, -.05, 2.22), (a0, -.05, 2.22)], "glass_dark")
    pc.strip_light(pc.Frame(m, (-149.9, -995.5), (0, 1)), 0, 0, 2.195, 1.25)


def tanque_norte(m):
    """Tank with a slab on pillars, edges in yellow and black."""
    t0, t1, s0, s1 = -114.2, -108.8, -1075.7, -1071.3
    for a in ((t0, t1, s0, s0 + .18), (t0, t1, s1 - .18, s1), (t0, t0 + .18, s0, s1), (t1 - .18, t1, s0, s1)):
        m.box(*a, pc.FOUNDATION, .75, "concrete_old", "concrete_light")
    m.flat([(t0 + .1, s0 + .1), (t1 - .1, s0 + .1), (t1 - .1, s1 - .1), (t0 + .1, s1 - .1)], .12, "concrete_old")
    for t in (t0 + .3, (t0 + t1) / 2, t1 - .3):
        for s in (s0 + .3, s1 - .3):
            m.box(t - .13, t + .13, s - .13, s + .13, pc.FOUNDATION, 1.92, "hazard_yellow")
    m.box(t0 - .1, t1 + .1, s0 - .1, s1 + .1, 1.90, 2.08, "concrete_old", "concrete")
    for (t, s), (u, v) in (((t0 - .1, s1 + .1), (1, 0)), ((t1 + .1, s0 - .1), (-1, 0)), ((t0 - .1, s0 - .1), (0, 1)), ((t1 + .1, s1 + .1), (0, -1))):
        f = pc.Frame(m, (t, s), (u, v))
        w = t1 - t0 + .2 if u else s1 - s0 + .2
        n = round(w / .4)
        for i in range(n):
            f.box(w * i / n, w * (i + 1) / n, -.02, .012, 1.89, 2.09, "hazard_yellow" if i % 2 else "black")


def caseta_vigilancia(m):
    """Guard hut beside the gate of the service road, on the terminal's side: the road to the apron passes on its west (video boJkEQttqEg, 0:39, August 2026)."""
    from aptkit import geom
    lawn = geom.ccw([(-175.15, -1038.2), (-176.3, -1036.6), (-177.2, -1033.6), (-177.45, -1030.6), (-177.3, -1026.8), (-175.15, -1026.0)])
    m.prism(lawn, -.3, .15, "kerb_yellow", "kerb_yellow")
    c = (sum(p[0] for p in lawn) / 6, sum(p[1] for p in lawn) / 6)
    m.flat([(c[0] + (t - c[0]) * .93, c[1] + (s - c[1]) * .965) for t, s in lawn], .165, "lawn")
    m.box(-175.3, -174.2, -1030.75, -1027.2, -.3, .17, "concrete", "concrete_walk")
    f = pc.Frame(m, (-174.55, -1030.35), (-1, 0))                      # gable to the car park
    w, d = 2.6, 2.7
    pc.wall(f, 0, w, pc.FOUNDATION, 2.2, "hut_grey", [(.95, 1.75, 1.05, 1.95)], .12, "white_block")
    pc.window(f, (.95, 1.75, 1.05, 1.95), 1, sill=None, depth=.05)
    f.box(-.012, w + .012, 0, .014, .1, .95, "hut_green")
    pc.wall(f.at(w, 0, 0, 90), 0, d, pc.FOUNDATION, 2.2, "hut_grey", [(.35, 1.15, .17, 2.05), (1.5, 2.4, 1.05, 1.95)], .12, "white_block")
    pc.door(f.at(w, 0, .17, 90), .35, 1.15, 1.88, 1, "hut_green", glass="glass_dark", depth=.05)
    pc.window(f.at(w, 0, 0, 90), (1.5, 2.4, 1.05, 1.95), 1, sill=None, depth=.05)
    pc.wall(f.at(w, -d, 0, 180), 0, w, pc.FOUNDATION, 2.2, "hut_grey", (), .12, "white_block")
    pc.wall(f.at(0, -d, 0, -90), 0, d, pc.FOUNDATION, 2.2, "hut_grey", (), .12, "white_block")
    g = f.at(w, 0, 0, 90)                                             # ridge runs away from the car park
    for a0, a1 in ((0, .12), (d - .12, d)):
        g.extrude([(0, 2.19), (-w, 2.19), (-w / 2, 2.78)], a0, a1, "hut_grey")
    pc.roof_sheet(g, -.35, d + .35, [(.40, 2.10), (-w / 2, 2.86), (-w - .40, 2.10)], .06, "roof_white", "roof_white", "light_grey")
    a, b = -180.35, -177.6                                             # closed gate, one leaf
    for t in (a, b):
        m.pipe([(t, -1031.2, -.4), (t, -1031.2, 2.35)], .055, "post_green")
    for z in (.12, 1.05, 1.98):
        m.pipe([(a, -1031.2, z), (b, -1031.2, z)], .025, "post_green")
    m.pipe([(a + .05, -1031.2, .14), (b - .05, -1031.2, 1.96)], .02, "post_green")
    m.double([(a, -1031.2, .12), (b, -1031.2, .12), (b, -1031.2, 1.98), (a, -1031.2, 1.98)], "chainlink_green")
    # disabled bay sign
    m.pipe([(-175.85, -1035.6, -.3), (-175.85, -1035.6, 2.2)], .05, "white")
    e = pc.Frame(m, (-175.50, -1035.68), (-1, 0))
    e.box(0, .70, -.02, .02, 1.75, 2.45, "white")
    e.box(.05, .65, .0, .025, 1.80, 1.98, "ramp_blue")
    e.box(.22, .48, .0, .026, 2.08, 2.36, "black")
