"""Blue baggage cart with bars and luggage (video of 2024): 1.5 x 2.6 m, grey deck, open sides."""
import random

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m, rnd = Mesh("baggage_bars", PROTOTYPE + "baggage_bars"), random.Random(4)
    w, n, floor, top = .78, 1.30, .62, 1.85
    m.box(-w, w, -n, n, floor - .07, floor, "metal_grey")
    for x in (-w + .03, w - .03):
        for y in [-n + .03 + (2 * n - .06) * i / 6 for i in range(7)]:
            m.tube((x, y, floor - .05), (x, y, top), .018, "royal_dark", 6)
        for z in (top, floor + .45):
            m.tube((x, -n + .02, z), (x, n - .02, z), .018, "royal_dark", 6)
    for y in (-n + .03, n - .03):
        for x in (-.4, 0, .4):
            m.tube((x, y, floor - .05), (x, y, top), .018, "royal_dark", 6)
        for z in (top, floor + .45):
            m.tube((-w + .02, y, z), (w - .02, y, z), .018, "royal_dark", 6)
    for y in (-n + .35, n - .35):
        m.box(-w + .02, w - .02, y - .04, y + .04, .20, .28, "royal")
        m.box(-.12, .12, y - .10, y + .10, .26, floor - .05, "royal")
        for x in (-w + .02, w - .02):
            m.tube((x - .05, y, .22), (x + .05, y, .22), .22, "tyre", 16)
            m.tube((x - .055, y, .22), (x + .055, y, .22), .11, "light_grey", 10)
    m.pipe([(0, n - .4, .24), (0, n + .55, .30), (0, n + .95, .20)], .028, "royal", 7)
    m.tube((-.16, n + .95, .20), (.16, n + .95, .20), .022, "metal_dark", 6)
    colours = ("black", "dark_grey", "navy_bag", "wine_bag", "teal_door", "white", "black")
    for x0, x1 in ((-w + .07, -.03), (.03, w - .07)):
        y = -n + .08
        while y < n - .45:
            d, z = rnd.uniform(.28, .5), floor - .01
            while z < top - .45:
                h = rnd.uniform(.25, .42)
                m.box(x0 + rnd.uniform(0, .05), x1 - rnd.uniform(0, .05), y, y + d - .03, z, z + h, rnd.choice(colours))
                z += h - .01
            y += d
    m.done()
