"""Apron light mast of SKTL, 12.9 m: slender steel pole, round platform with a rail, lamps above it looking at the apron (+y). Photos 2014 and 2022."""
import math

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("mast_platform", PROTOTYPE + "mast_platform")
    m.box(-.40, .40, -.40, .40, -.6, .12, "concrete")
    m.tube((0, 0, .05), (0, 0, 6.5), .13, "metal_grey", 12, .10)
    m.tube((0, 0, 6.4), (0, 0, 12.9), .10, "metal_grey", 12, .06)
    r, n, z = .80, 12, 11.35
    ring = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    m.prism(ring, z - .05, z, "metal_dark")
    for h in (.5, .95):
        m.pipe([(x, y, z + h) for x, y in ring + ring[:1]], .016, "metal_grey", 5)
    for x, y in ring[::2]:
        m.tube((x, y, z - .02), (x, y, z + .96), .016, "metal_grey", 5)
    m.box(-1.05, 1.05, -.05, .05, 12.55, 12.63, "metal_dark")                    # cross arm
    c, k = math.cos(math.radians(32)), math.sin(math.radians(32))
    for i, x in enumerate((-.85, -.30, .30, .85)):
        zc, w, h = 12.86, .24, .21
        box = [[(x + a * w, .22 + d * .09 * c + b * h * k, zc - d * .09 * k + b * h * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))] for d in (1, -1)]
        m.face(box[0], "lamp_flood")
        m.face(box[1][::-1], "metal_dark")
        for j in range(4):
            q = (j + 1) % 4
            m.face([box[0][q], box[0][j], box[1][j], box[1][q]], "metal_dark")
        m.box(x - .03, x + .03, -.02, .20, 12.58, 12.80, "metal_dark")
    m.box(-.18, .18, .10, .24, 1.0, 1.55, "light_grey")
    m.done(35)
