"""Six cones with a white collar, one inside the other, at the apron end of the main walk (video of February 2024)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("cone_stack", PROTOTYPE + "cone_stack")
    m.box(-.18, .18, -.18, .18, 0, .03, "orange_cone")
    for i in range(6):
        z, dx = .085 * i, .012 * (i % 3 - 1)
        if i:
            m.box(-.17 + dx, .17 + dx, -.17, .17, z, z + .025, "orange_cone")
        m.tube((dx, 0, z + .02), (dx, 0, z + .115 if i < 5 else z + .26), .135, "orange_cone", 16, .118 if i < 5 else .094)
    z = .425
    m.tube((.012, 0, z + .26), (.012, 0, z + .42), .096, "white", 16, .064)
    m.tube((.012, 0, z + .42), (.012, 0, z + .66), .064, "orange_cone", 16, .024)
    m.done(35)
