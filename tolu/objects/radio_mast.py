"""Red and white lattice mast in front of the blue plant room, 16.5 m (video of February 2024): triangular section of .65 m, short bracket at 10 m, two whips on top."""
import math

from aptkit.mesh import PROTOTYPE, Mesh

BANDS = ((-.05, 1.24, "red"), (1.24, 5.0, "white"), (5.0, 8.8, "red"), (8.8, 12.7, "white"), (12.7, 16.5, "red"))


def colour(z):
    return next(c for a, b, c in BANDS if z < b or b == 16.5)


def build(ap):
    m = Mesh("radio_mast", PROTOTYPE + "radio_mast")
    m.box(-.55, .55, -.55, .55, -.6, .12, "concrete_old")
    legs = [(.375 * math.cos(math.radians(a)), .375 * math.sin(math.radians(a))) for a in (90, 210, 330)]
    for x, y in legs:
        for a, b, c in BANDS:
            m.tube((x, y, a), (x, y, b), .026, c, 6)
    n = 30
    for i in range(n):
        z0, z1 = .15 + 16.3 * i / n, .15 + 16.3 * (i + 1) / n
        for k in range(3):
            p, q = legs[k], legs[(k + 1) % 3]
            if i % 2:
                p, q = q, p
            m.tube((*p, z0), (*q, z1), .012, colour((z0 + z1) / 2), 4)
            m.tube((*p, z1), (*q, z1), .010, colour(z1 - .01), 4)
    m.pipe([(-.32, -.18, 10.0), (-.95, -.30, 10.0), (-.95, -.30, 10.35)], .022, "metal_grey", 6)
    m.box(-1.03, -.87, -.38, -.22, 9.80, 10.02, "light_grey")
    m.tube((legs[0][0], legs[0][1], 16.4), (legs[0][0], legs[0][1], 17.25), .014, "metal_grey", 5)
    m.tube((legs[1][0], legs[1][1], 16.4), (legs[1][0], legs[1][1], 16.95), .030, "metal_dark", 7)
    m.pipe([(.02, .34, .1), (.02, .34, 16.3)], .018, "black", 4)
    m.done(35)
