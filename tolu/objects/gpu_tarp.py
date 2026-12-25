"""Ground power unit under a blue tarpaulin at the edge of the apron (video of February 2024): 2.45 m long, 1.45 m high, grey body with its radiator at +y, four rubber wheels."""
import math

from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("gpu_tarp", PROTOTYPE + "gpu_tarp")
    m.box(-.55, .55, -1.15, 1.20, .42, .54, "metal_dark")
    m.box(-.58, .58, .10, 1.22, .54, 1.42, "light_grey", "metal_grey")
    m.box(-.46, .46, 1.21, 1.235, .66, 1.30, "grille")                       # radiator
    for i in range(9):
        z = .69 + .068 * i
        m.box(-.46, .46, 1.23, 1.25, z, z + .022, "metal_grey")
    for x in (-.585, .585):                                                  # side louvre and frame
        m.box(x - .012, x + .012, .62, 1.12, .70, 1.28, "grille")
    m.tube((.28, .95, 1.40), (.28, .95, 1.62), .045, "metal_dark", 8)
    m.box(-.40, -.12, .80, 1.05, 1.41, 1.50, "metal_dark")
    # tarpaulin: ridged cloth over the -y half, hanging lower at the corners
    n, k = 10, 9
    top = lambda x, y: 1.47 + .025 * math.sin(5.1 * y + 2.3 * x) + .02 * math.sin(9 * x + y)
    ys = [-1.27 + (1.75) * i / n for i in range(n + 1)]
    xs = [-.64 + 1.28 * i / k for i in range(k + 1)]
    for i in range(n):
        for j in range(k):
            a, b, c, d = xs[j], xs[j + 1], ys[i], ys[i + 1]
            m.face([(a, c, top(a, c)), (b, c, top(b, c)), (b, d, top(b, d)), (a, d, top(a, d))], "tarp_blue")
    low = lambda u: .30 + .16 * math.sin(3.3 * u) ** 2 + .10 * math.sin(7.1 * u + 1)
    fold = lambda u, z: .035 * math.sin(11 * u) * (1.47 - z)
    rows = (0.0, .35, .7, 1.0)
    for sx in (-1, 1):
        for i in range(n):
            for r0, r1 in zip(rows, rows[1:]):
                q = []
                for y, r in ((ys[i], r1), (ys[i + 1], r1), (ys[i + 1], r0), (ys[i], r0)):
                    z0, u = top(sx * .64, y), y + sx
                    bottom = low(u) + max(0, y - .05) * .75
                    z = z0 + (bottom - z0) * r
                    q.append((sx * (.64 + .05 * r + fold(u, z)), y, z))
                m.double(q if sx > 0 else q[::-1], "tarp_blue")
    for j in range(k):
        for r0, r1 in zip(rows, rows[1:]):
            q = []
            for x, r in ((xs[j], r1), (xs[j + 1], r1), (xs[j + 1], r0), (xs[j], r0)):
                z0 = top(x, -1.27)
                z = z0 + (low(x + 3) - z0) * r
                q.append((x * (1 + .078 * r), -1.27 - .05 * r - fold(x + 3, z), z))
            m.double(q, "tarp_blue")
    for y, r in ((-.82, .24), (.82, .27)):
        m.tube((-.50, y, r), (.50, y, r), .035, "metal_dark", 7)
        for x in (-.60, .60):
            m.tube((x - .085, y, r), (x + .085, y, r), r, "tyre", 20)
            m.tube((x - .09, y, r), (x + .09, y, r), r * .55, "light_grey", 14)
            m.tube((x - .095, y, r), (x + .095, y, r), r * .18, "metal_dark", 8)
    m.pipe([(0, -1.1, .40), (0, -1.75, .28), (0, -1.85, .24)], .028, "hazard_yellow", 7)
    m.done(38)
