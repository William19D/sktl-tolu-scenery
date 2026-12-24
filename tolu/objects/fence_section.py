"""One 2.5 m section of the perimeter fence, Street View 2014: dark green post with an arm outwards, mesh, three barbed wires, low concrete kerb.
Post at the origin, next post towards +y, outside is +x."""
from aptkit.mesh import PROTOTYPE, Mesh

STEP, OVERLAP = 2.5, .07


def section(m, brace=False):
    end = STEP + OVERLAP
    m.tube((0, 0, -.4), (0, 0, 1.98), .032, "post_green", 7)
    m.tube((0, 0, 1.96), (.30, 0, 2.30), .028, "post_green", 7)
    m.double([(0, 0, .10), (0, end, .10), (0, end, 1.95), (0, 0, 1.95)], "chainlink_green")
    m.tube((0, 0, 1.95), (0, end, 1.95), .012, "post_green", 4)
    m.box(-.10, .10, 0, end, -.35, .13, "concrete_old", "concrete")
    for k in range(1, 4):
        a = (.095 * k, 1.98 + .105 * k)
        m.tube((a[0], 0, a[1]), (a[0], end, a[1]), .005, "steel", 3)
    if brace:
        m.tube((-.02, .02, 1.72), (-.02, 1.75, .10), .024, "post_green", 6)
        m.tube((-.02, 0, 1.72), (-1.15, 0, -.05), .024, "post_green", 6)
        m.box(-1.35, -.95, -.2, .2, -.3, .07, "concrete_old")


def build(ap):
    m = Mesh("fence_section", PROTOTYPE + "fence_section")
    section(m)
    m.done()
