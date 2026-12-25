"""Plain orange cone without a band, .75 m (video of February 2024)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("cone", PROTOTYPE + "cone")
    m.box(-.19, .19, -.19, .19, 0, .035, "orange_cone")
    m.tube((0, 0, .03), (0, 0, .10), .150, "orange_cone", 18, .130)
    m.tube((0, 0, .10), (0, 0, .75), .130, "orange_cone", 18, .032)
    m.done(35)
