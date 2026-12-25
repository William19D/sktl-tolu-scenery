"""Wheeled extinguisher, yellow, standing against the facade with its two-handed frame upright (video of February 2024): 1.25 m high. The front is +y."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("extinguisher_wheeled", PROTOTYPE + "extinguisher_wheeled")
    m.tube((0, 0, .16), (0, 0, .82), .165, "hazard_yellow", 20)
    m.tube((0, 0, .82), (0, 0, .90), .165, "hazard_yellow", 20, .075)
    m.tube((0, 0, .90), (0, 0, .98), .035, "metal_grey", 10)
    m.box(-.05, .05, -.03, .05, .96, 1.03, "black")
    m.box(-.085, .085, .155, .172, .46, .70, "white")
    m.pipe([(-.15, -.15, .12), (-.15, -.17, 1.22), (.15, -.17, 1.22), (.15, -.15, .12)], .016, "hazard_yellow", 7)
    for z in (.38, .74):
        m.tube((-.15, -.155, z), (.15, -.155, z), .012, "hazard_yellow", 6)
    m.tube((-.24, -.12, .14), (.24, -.12, .14), .014, "metal_dark", 6)
    for x in (-.23, .23):
        m.tube((x - .03, -.12, .14), (x + .03, -.12, .14), .14, "tyre", 16)
        m.tube((x - .033, -.12, .14), (x + .033, -.12, .14), .06, "light_grey", 10)
    m.pipe([(.05, .02, 1.0), (.20, .06, .92), (.21, .06, .50), (.12, .13, .34), (.05, .19, .52)], .014, "black", 6)
    m.done(38)
