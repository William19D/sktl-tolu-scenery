"""Grey pole with one small lamp head north of the access road (video of February 2024): 8.4 m. The arm looks towards +y."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("pole_lamp", PROTOTYPE + "pole_lamp")
    m.tube((0, 0, -.6), (0, 0, 8.4), .12, "concrete_old", 12, .075)
    m.pipe([(0, 0, 8.05), (0, .35, 8.25), (0, .70, 8.32)], .025, "metal_grey", 7)
    m.box(-.10, .10, .55, 1.05, 8.30, 8.38, "metal_white")
    m.face([(-.07, .62, 8.295), (-.07, .98, 8.295), (.07, .98, 8.295), (.07, .62, 8.295)], "lamp_white")
    m.done(35)
