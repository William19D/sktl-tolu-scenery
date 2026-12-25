"""Long navy trolley with a looped handle at each end, light blue wheels and one blue suitcase (video of February 2024): deck of 1.95 x .68 m."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("trolley_long", PROTOTYPE + "trolley_long")
    w, n, z = .34, .975, .36
    m.box(-w, w, -n, n, z - .07, z, "navy_frame", "navy_deck")
    for y, s in ((-n + .03, -1), (n - .03, 1)):
        for x in (-w + .03, w - .03):
            m.pipe([(x, y, z - .04), (x, y, .98), (x * .92, y + s * .17, 1.24)], .018, "navy_frame", 7)
        m.pipe([(-(w - .03) * .92, y + s * .17, 1.24), (-(w - .03) * .80, y + s * .205, 1.29), ((w - .03) * .80, y + s * .205, 1.29), ((w - .03) * .92, y + s * .17, 1.24)], .018, "navy_frame", 7)
        for h in (.62, .92):
            m.tube((-w + .03, y, h), (w - .03, y, h), .013, "navy_frame", 6)
        for x in (-w + .08, w - .08):
            yy = y - s * .16
            m.box(x - .035, x + .035, yy - .035, yy + .035, .16, z - .06, "wheel_blue")
            m.tube((x - .025, yy, .115), (x + .025, yy, .115), .115, "wheel_blue", 16)
            m.tube((x - .03, yy, .115), (x + .03, yy, .115), .045, "light_grey", 10)
    for h in (.60, .92):
        m.tube((-w + .03, -n + .03, h), (-w + .03, n - .03, h), .013, "navy_frame", 6)
    m.box(-.21, .24, -n + .10, -n + .62, z + .005, z + .33, "teal_bag")
    m.box(-.215, .245, -n + .095, -n + .625, z + .155, z + .175, "navy_bag")
    m.tube((.0, -n + .28, z + .35), (.0, -n + .44, z + .35), .012, "black", 6)
    m.done(38)
