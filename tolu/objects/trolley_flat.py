"""Blue flat trolley with a push bar, empty (videos of 2024 and 2025)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("trolley_flat", PROTOTYPE + "trolley_flat")
    m.box(-.60, .60, -1.1, 1.1, .42, .50, "royal", "metal_grey")
    for x in (-.55, .55):
        m.tube((x, -1.06, .45), (x, -1.06, 1.25), .02, "royal", 7)
    for z in (.85, 1.25):
        m.tube((-.55, -1.06, z), (.55, -1.06, z), .02, "royal", 7)
    for y in (-.8, .8):
        m.box(-.5, .5, y - .03, y + .03, .16, .22, "royal")
        m.box(-.08, .08, y - .06, y + .06, .20, .44, "royal")
        for x in (-.52, .52):
            m.tube((x - .04, y, .17), (x + .04, y, .17), .17, "tyre", 14)
            m.tube((x - .045, y, .17), (x + .045, y, .17), .09, "light_grey", 10)
    m.pipe([(0, 1.05, .40), (0, 1.75, .22)], .022, "royal", 7)
    m.done()
