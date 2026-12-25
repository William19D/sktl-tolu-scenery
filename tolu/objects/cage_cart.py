"""Navy cart with upright bars on its four sides, empty, black rubber wheels and a draw bar (video of February 2024, 13:22)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("cage_cart", PROTOTYPE + "cage_cart")
    w, n, floor, top = .74, 1.05, .52, 1.78
    m.box(-w, w, -n, n, floor - .06, floor, "navy_frame", "metal_grey")
    for x in (-w + .02, w - .02):
        for i in range(12):
            y = -n + .02 + (2 * n - .04) * i / 11
            m.tube((x, y, floor - .04), (x, y, top), .013, "navy_frame", 5)
        for z in (top, floor + .02):
            m.tube((x, -n + .02, z), (x, n - .02, z), .017, "navy_frame", 6)
    for y in (-n + .02, n - .02):
        for i in range(1, 8):
            x = -w + .02 + (2 * w - .04) * i / 8
            m.tube((x, y, floor - .04), (x, y, top), .013, "navy_frame", 5)
        for z in (top, floor + .02):
            m.tube((-w + .02, y, z), (w - .02, y, z), .017, "navy_frame", 6)
    for y in (-n + .30, n - .30):
        m.box(-w + .06, w - .06, y - .035, y + .035, .19, .26, "navy_frame")
        m.box(-.10, .10, y - .08, y + .08, .24, floor - .05, "navy_frame")
        for x in (-w + .05, w - .05):
            m.tube((x - .045, y, .21), (x + .045, y, .21), .21, "tyre", 16)
            m.tube((x - .05, y, .21), (x + .05, y, .21), .10, "light_grey", 10)
    m.pipe([(0, n - .3, .23), (0, n + .50, .26), (0, n + .85, .20)], .024, "navy_frame", 7)
    m.tube((-.14, n + .85, .20), (.14, n + .85, .20), .02, "metal_dark", 6)
    m.done()
