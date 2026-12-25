"""Apron light mast of SKTL, 12.9 m: slender steel pole, three square LED projectors looking at the apron (+y), dome camera on a white bent arm (+x),
small fixed camera under it, steps. Frame of 13:07 of the video of February 2024; the round platform of the photos of 2014 and 2022 is gone there."""
import math

from aptkit.mesh import PROTOTYPE, Mesh

LAMPS = ((-.66, 12.98), (0, 12.93), (.66, 12.98))


def build(ap):
    m = Mesh("mast_apron", PROTOTYPE + "mast_apron")
    m.box(-.40, .40, -.40, .40, -.6, .12, "concrete")
    m.tube((0, 0, .05), (0, 0, 6.5), .115, "metal_grey", 12, .090)
    m.tube((0, 0, 6.4), (0, 0, 12.75), .090, "metal_grey", 12, .062)
    m.tube((0, 0, 12.7), (0, 0, 13.45), .012, "metal_dark", 5)
    m.pipe([(-.92, 0, 12.68), (0, 0, 12.60), (.92, 0, 12.68)], .032, "metal_grey", 7)          # arm, a little open upwards
    c, k = math.cos(math.radians(26)), math.sin(math.radians(26))
    for x, zc in LAMPS:
        w, h = .225, .25
        box = [[(x + a * w, .16 + d * .05 * c + b * h * k, zc - d * .05 * k + b * h * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))] for d in (1, -1)]
        m.face(box[0], "metal_dark")
        m.face([(x + a * (w - .035), .16 + .053 * c + b * k, zc - .053 * k + b * c) for a, b in ((1, -.12), (-1, -.12), (-1, h - .035), (1, h - .035))], "lamp_flood")
        m.face(box[1][::-1], "metal_dark")
        for j in range(4):
            q = (j + 1) % 4
            m.face([box[0][q], box[0][j], box[1][j], box[1][q]], "metal_dark")
        m.box(x - .05, x + .05, -.02, .14, 12.60, 12.78, "metal_dark")
    m.tube((.115, 0, 7.98), (.115, 0, 8.72), .045, "white", 10)                                   # dome camera
    m.pipe([(.115, 0, 8.68), (.20, 0, 8.86), (.40, 0, 8.93), (.90, 0, 9.00), (.95, 0, 8.93), (.95, 0, 8.78)], .026, "white", 8)
    m.tube((.95, 0, 8.68), (.95, 0, 8.80), .085, "white", 16, .060)
    m.tube((.95, 0, 8.56), (.95, 0, 8.68), .045, "glass_black", 16, .078)
    m.box(-.02, .16, -.06, .06, 7.62, 7.76, "light_grey")
    m.tube((.16, .02, 7.69), (.33, .10, 7.66), .045, "white", 12)
    m.tube((.33, .10, 7.66), (.345, .107, 7.657), .036, "glass_black", 12)
    for i in range(10):
        s, z = (1 if i % 2 else -1), 2.4 + .42 * i
        m.tube((s * .06, 0, z), (s * .25, 0, z), .010, "steel", 5)
    m.box(-.14, .14, .08, .22, 1.0, 1.45, "light_grey")
    m.done(35)
