"""Red and white lattice mast, 8 m, with an instrument box (satellite and airside videos): west of the runway."""
import math

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("met_mast", PROTOTYPE + "met_mast")
    m.box(-.45, .45, -.45, .45, -.5, .12, "concrete")
    r, H, n = .24, 8.0, 8
    legs = [(r * math.cos(a), r * math.sin(a)) for a in (.52, 2.62, 4.71)]
    for i in range(n):
        z0, z1, mat = .1 + (H - .1) * i / n, .1 + (H - .1) * (i + 1) / n, "red" if i % 2 == 0 else "white"
        for x, y in legs:
            m.tube((x, y, z0), (x, y, z1), .022, mat, 6)
        for (a, b), (c, d) in zip(legs, legs[1:] + legs[:1]):
            m.tube((a, b, z0), (c, d, (z0 + z1) / 2), .011, mat, 4)
            m.tube((c, d, (z0 + z1) / 2), (a, b, z1), .011, mat, 4)
    m.box(-.26, .26, -.26, .20, 7.94, 8.0, "metal_grey")
    m.tube((0, -.0, 7.9), (0, 0, 9.2), .02, "metal_grey", 6)
    m.box(-.9, .9, -.02, .02, 7.95, 8.0, "metal_grey")
    for x in (-.85, .85):
        m.tube((x, 0, 7.98), (x, 0, 8.35), .015, "metal_grey", 6)
        m.tube((x, 0, 8.33), (x, 0, 8.42), .09, "metal_dark", 8)
    m.box(-.28, .28, .22, .50, 1.1, 1.8, "white")
    m.box(-.05, .05, -.26, .25, 1.3, 1.5, "metal_grey")
    m.box(-.24, .24, .08, .14, 1.36, 1.44, "metal_grey")
    m.done()
