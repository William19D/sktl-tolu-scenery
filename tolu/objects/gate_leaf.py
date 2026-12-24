"""Leaf of the green gate across the service road, 3.3 m, hinge post at the origin, leaf towards +y."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("gate_leaf", PROTOTYPE + "gate_leaf")
    m.box(-.13, .13, -.38, -.12, -.5, 2.35, "white")                             # masonry post
    m.box(-.16, .16, -.41, -.09, 2.33, 2.41, "concrete_light")
    for z in (.35, 1.75):
        m.box(-.03, .03, -.14, .05, z, z + .08, "post_green")
    w = 3.25
    for y in (.03, w):
        m.tube((0, y, .08), (0, y, 2.0), .03, "post_green", 7)
    for z in (.10, 1.05, 1.98):
        m.tube((0, .03, z), (0, w, z), .025, "post_green", 7)
    m.tube((0, .05, .12), (0, w - .02, 1.96), .02, "post_green", 6)
    m.double([(0, .03, .1), (0, w, .1), (0, w, 1.98), (0, .03, 1.98)], "chainlink_green")
    m.done()
