"""Concrete pole with two cross arms, cut-outs, transformer and meter box beside the substation (Street View 2014)."""
import math

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("pole_transformer", PROTOTYPE + "pole_transformer")
    m.tube((0, 0, -.6), (0, 0, 11.2), .19, "concrete_old", 12, .11)
    for z, w in ((10.75, 1.35), (9.7, 1.2)):
        m.box(-w, w, -.18, -.08, z, z + .11, "metal_grey")
        for x in (-w + .1, .45, w - .1):
            m.tube((x, -.13, z + .10), (x, -.13, z + .36), .05, "dark_grey", 8, .03)
    for x in (-1.1, .45, 1.1):
        m.box(x - .06, x + .06, -.34, -.16, 9.35, 9.75, "dark_grey")
    m.tube((-.0, .50, 6.55), (0, .50, 7.65), .33, "light_grey", 14)
    m.box(-.12, .12, .08, .30, 6.8, 7.4, "metal_grey")
    for x in (-.17, .17):
        m.tube((x, .50, 7.6), (x, .50, 7.95), .05, "dark_grey", 8)
    m.box(-.36, .36, .14, .44, 1.05, 2.05, "light_grey")
    m.box(-.22, .22, .15, .36, 2.4, 3.0, "light_grey")
    m.tube((0, .24, 2.0), (0, .20, 6.7), .04, "metal_grey", 8)
    m.done(35)
