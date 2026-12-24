"""Small flag of Colombia on a thin white pole beside the path (video of 2024), 3.3 m."""
import math

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("flag_small", PROTOTYPE + "flag_small")
    m.tube((0, 0, -.4), (0, 0, 3.3), .022, "metal_white", 8, .016)
    n, w = 10, .95
    q = lambda x, z: (.10 * math.sin(5 * x + z) * x, x * .95, z - .22 * x * x)
    for mat, z1, z0 in (("yellow", 3.24, 2.93), ("blue", 2.93, 2.775), ("red", 2.775, 2.62)):
        for i in range(n):
            a, b = w * i / n, w * (i + 1) / n
            m.double([q(a, z0), q(b, z0), q(b, z1), q(a, z1)], mat)
    m.done(35)
