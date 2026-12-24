"""Concrete pole with an orange device on top and a street lamp (Street View 2014). The device looks like a hooded siren; it is modelled as seen."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("mast_siren", PROTOTYPE + "mast_siren")
    m.tube((0, 0, -.6), (0, 0, 11.6), .17, "concrete_old", 12, .10)
    m.tube((0, 0, 11.55), (0, 0, 12.05), .21, "orange_paint", 14, .30)
    m.tube((0, -.32, 12.30), (0, .30, 12.38), .30, "orange_paint", 14, .34)
    m.tube((0, .28, 12.38), (0, .33, 12.385), .27, "dark_grey", 14)
    m.pipe([(0, 0, 7.4), (0, .55, 7.9), (0, 1.35, 8.25)], .03, "metal_grey", 7)
    m.hexa([(-.13, 1.95, 8.34), (-.13, 1.25, 8.14), (.13, 1.25, 8.14), (.13, 1.95, 8.34)][::-1], [(-.08, 1.95, 8.47), (-.08, 1.25, 8.32), (.08, 1.25, 8.32), (.08, 1.95, 8.47)][::-1], "light_grey")
    m.face([(-.10, 1.38, 8.165), (-.10, 1.86, 8.30), (.10, 1.86, 8.30), (.10, 1.38, 8.165)], "lamp_warm")
    m.box(-.14, .14, .12, .32, 1.6, 2.0, "light_grey")
    m.done(35)
