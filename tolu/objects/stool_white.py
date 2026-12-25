"""White plastic stool of the apron worker (video of February 2024)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("stool_white", PROTOTYPE + "stool_white")
    m.box(-.15, .15, -.15, .15, .42, .45, "white")
    for x in (-1, 1):
        for y in (-1, 1):
            m.tube((x * .17, y * .17, 0), (x * .125, y * .125, .43), .020, "white", 6)
    for z in (.30,):
        for s in (-1, 1):
            m.tube((-.135, s * .135, z), (.135, s * .135, z), .010, "white", 5)
            m.tube((s * .135, -.135, z), (s * .135, .135, z), .010, "white", 5)
    m.done(35)
