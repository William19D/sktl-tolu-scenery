"""Folding tent of the works, 3.3 x 3.3 m: white in the official video of 2026 (V3, 0:06), pale blue and 3.3 m wide at the same place in the aerial of August 2026 (V1)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("site_tent", PROTOTYPE + "site_tent")
    h, eave, top = 1.65, 2.12, 3.05
    corner = [(-h, -h), (h, -h), (h, h), (-h, h)]
    for a, b in zip(corner, corner[1:] + corner[:1]):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        k = (mid[0] * .5, mid[1] * .5)
        m.double([(*a, eave), (*b, eave), (b[0] * .5, b[1] * .5, eave + .40), (a[0] * .5, a[1] * .5, eave + .40)], "tent_cloth")      # cloth sags between the eave and the peak
        m.double([(a[0] * .5, a[1] * .5, eave + .40), (b[0] * .5, b[1] * .5, eave + .40), (0, 0, top)], "tent_cloth")
        m.double([(*a, eave - .26), (*b, eave - .26), (*b, eave), (*a, eave)], "tent_cloth")                                               # valance
        m.tube((a[0] * .975, a[1] * .975, eave - .03), (b[0] * .975, b[1] * .975, eave - .03), .014, "tent_leg", 6)
        for q, r in ((a, mid), (mid, b)):                                                                                               # scissor bars of the frame
            m.tube((q[0] * .972, q[1] * .972, eave - .06), (r[0] * .972, r[1] * .972, eave - .34), .010, "tent_leg", 5)
            m.tube((q[0] * .966, q[1] * .966, eave - .34), (r[0] * .966, r[1] * .966, eave - .06), .010, "tent_leg", 5)
    for x, y in corner:
        x, y = x * .975, y * .975
        m.tube((x, y, .02), (x, y, eave - .02), .022, "tent_leg", 8)
        m.box(x - .07, x + .07, y - .07, y + .07, -.02, .025, "tent_leg")
        m.box(x - .15 if x > 0 else x - .03, x + .03 if x > 0 else x + .15, y - .15 if y > 0 else y - .03, y + .03 if y > 0 else y + .15, .025, .22, "tent_weight")     # sand bag on each foot
    m.done(35)
