"""Loose material: heaps and ridges of earth as height fields. Loaded by the models heap_base and earth_ridge_*. The foot goes under the ground, so no edge shows."""
import math
import random

from aptkit.mesh import PROTOTYPE, Mesh


def noise(seed, cell):
    """Smooth noise between -1 and 1 with details of `cell` metres."""
    table = {}

    def at(i, j):
        if (i, j) not in table:
            table[i, j] = random.Random(seed * 1000003 + i * 8191 + j).uniform(-1, 1)
        return table[i, j]

    def f(x, y):
        u, v = x / cell, y / cell
        i, j = math.floor(u), math.floor(v)
        a, b = u - i, v - j
        a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
        return (at(i, j) * (1 - a) + at(i + 1, j) * a) * (1 - b) + (at(i, j + 1) * (1 - a) + at(i + 1, j + 1) * a) * b
    return f


def cones(humps, slope=.80, round_=.28, k=9.0):
    """Material dumped load by load: (x, y, height) of each cone at its angle of rest, melted into one surface."""
    def h(x, y):
        z = [top - slope * (math.sqrt((x - cx) ** 2 + (y - cy) ** 2 + round_ ** 2) - round_) for cx, cy, top in humps]
        m = max(z)
        return m + math.log(sum(math.exp(k * (v - m)) for v in z)) / k
    return h


def field(m, height, box, mat, cell, seed, low=-.25, jitter=.28):
    """Faces of z = height(x, y) over box = (x0, x1, y0, y1); cells that lie wholly under the ground are left out."""
    x0, x1, y0, y1 = box
    nx, ny, rnd, p = round((x1 - x0) / cell), round((y1 - y0) / cell), random.Random(seed), {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = x0 + (x1 - x0) * i / nx + rnd.uniform(-jitter, jitter) * cell, y0 + (y1 - y0) * j / ny + rnd.uniform(-jitter, jitter) * cell
            p[i, j] = (x, y, max(low, height(x, y)))
    rim = max(p[i, j][2] for i in range(nx + 1) for j in range(ny + 1) if i in (0, nx) or j in (0, ny))
    if rim > -.03:
        raise SystemExit(f"FAIL  {m.name}: the heap reaches the border of its box at {rim:.2f} m")
    for i in range(nx):
        for j in range(ny):
            a, b, c, d = p[i, j], p[i + 1, j], p[i + 1, j + 1], p[i, j + 1]
            if max(q[2] for q in (a, b, c, d)) < -.02:
                continue
            for q in ((a, b, c), (a, c, d)) if abs(a[2] - c[2]) < abs(b[2] - d[2]) else ((a, b, d), (b, c, d)):
                m.face(q, mat)


def hull(m, height, box, mat, cell):
    """The same heap in few large triangles that stay 3 cm under the surface: never seen from near. The far levels of detail keep the largest faces first, so there the heap is this
    hull; without it they kept some small triangles and the heap had holes (check model). Its material needs `keep`, or the bake removes it as hidden."""
    x0, x1, y0, y1 = box
    nx, ny = round((x1 - x0) / cell), round((y1 - y0) / cell)
    at = {(i, j): (x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny) for i in range(nx + 1) for j in range(ny + 1)}
    z = {k: max(-.25, height(*q)) - .03 for k, q in at.items()}
    faces = [f for i in range(nx) for j in range(ny) for f in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1)))]
    n = 6
    weights = [(a / n, b / n, (n - a - b) / n) for a in range(n + 1) for b in range(n + 1 - a)]
    probe = [[(w, max(-.25, height(*(sum(u * at[k][c] for u, k in zip(w, f)) for c in (0, 1)))) - .03) for w in weights] for f in faces]
    for _ in range(60):
        worst = 0.0
        for f, points in zip(faces, probe):
            for w, limit in points:
                over = sum(u * z[k] for u, k in zip(w, f)) - limit
                if over > .004:
                    worst, share = max(worst, over), sum(u * u for u in w)
                    for u, k in zip(w, f):
                        z[k] -= over * u / share
        if worst <= .004:
            break
    for f in faces:
        if max(z[k] for k in f) > .02:
            m.face([(*at[k], z[k]) for k in f], mat)


def stones(m, height, box, mat, n, size, seed, foot=.55):
    """Clods and stones, half buried and following the slope; most of them have rolled down to the foot."""
    rnd, k, tries = random.Random(seed), 0, 0
    x0, x1, y0, y1 = box
    ground = lambda x, y: max(0.0, height(x, y))
    while k < n and tries < 60 * n:
        tries += 1
        x, y = rnd.uniform(x0 + .3, x1 - .3), rnd.uniform(y0 + .3, y1 - .3)
        z = height(x, y)
        if z < -.40 or (z > foot and rnd.random() > .30):
            continue
        r, turn, sides = size[0] + (size[1] - size[0]) * rnd.random() ** 2, rnd.uniform(0, 6.28), 7
        shape, rings, tall = [rnd.uniform(.74, 1.22) for _ in range(sides)], [], rnd.uniform(.45, .85)
        low = min(ground(x + r * math.cos(q), y + r * math.sin(q)) for q in (0, 1.57, 3.14, 4.71)) - .06 - r * .3     # the foot is under the soil all round: no gap below it
        for wide, up in ((1.0, None), (1.0, .18), (.66, .78)):
            ring = []
            for i in range(sides):
                q, w = turn + 2 * math.pi * (i + rnd.uniform(-.2, .2)) / sides, r * wide * shape[i]
                u, v = x + w * math.cos(q), y + w * math.sin(q)
                ring.append((u, v, low if up is None else ground(u, v) + r * tall * up * rnd.uniform(.75, 1.25)))
            rings.append(ring)
        top = (sum(q[0] for q in rings[2]) / sides, sum(q[1] for q in rings[2]) / sides, sum(q[2] for q in rings[2]) / sides + r * tall * .16)
        for i in range(sides):
            j = (i + 1) % sides
            for a, b in zip(rings, rings[1:]):
                m.face((a[i], a[j], b[j]), mat)
                m.face((a[i], b[j], b[i]), mat)
            m.face((rings[2][i], rings[2][j], top), mat)
        k += 1


def weeds(m, height, box, mats, n, seed):
    """Tufts that have come up since the soil was piled: the aerial of August shows green on the ridge."""
    rnd, k, tries = random.Random(seed), 0, 0
    x0, x1, y0, y1 = box
    while k < n and tries < 60 * n:
        tries += 1
        x, y = rnd.uniform(x0 + .2, x1 - .2), rnd.uniform(y0 + .2, y1 - .2)
        z = height(x, y)
        if z < -.30:
            continue
        for _ in range(rnd.randint(7, 11)):
            q, long, lean, w = rnd.uniform(0, 6.28), rnd.uniform(.16, .40), rnd.uniform(.25, .95), rnd.uniform(.009, .018)
            c, s, bx, by = math.cos(q), math.sin(q), x + rnd.uniform(-.07, .07), y + rnd.uniform(-.07, .07)
            foot, mat = max(0.0, height(bx, by)) - .05, rnd.choice(mats)
            at = lambda f, side: (bx + c * lean * long * f * f - s * w * side, by + s * lean * long * f * f + c * w * side, foot + long * f * (1 - .25 * lean * f))
            m.double([at(-.12, -1), at(-.12, 1), at(.55, .8), at(.55, -.8)], mat)
            m.double([at(.55, -.8), at(.55, .8), at(1, 0)], mat)
        k += 1


def ridge(name, long, wide, high, seed):
    """Ridge of dug soil along y: loads dumped one beside the other and pushed with the blade."""
    m, rnd, slope = Mesh(name, PROTOTYPE + name), random.Random(seed), high / (wide * .42)
    n, reach, humps = max(4, round(long / 2.6)), high / slope, []
    for i in range(n):
        y = -long / 2 + reach * .92 + (long - 2 * reach * .92) * i / (n - 1)
        humps.append((rnd.uniform(-.10, .10) * wide, y + rnd.uniform(-.4, .4), high * rnd.uniform(.72, 1.0)))
    body, big, mid, small = cones(humps, slope, .75, 6.0), noise(seed, 1.7), noise(seed + 40, .8), noise(seed + 80, .40)

    def height(x, y):
        z = body(x, y)
        return z + (.17 * big(x, y) + .16 * mid(x, y) + .11 * small(x, y)) * min(1, max(.2, z / .5))
    box = (-wide / 2 - 1.6, wide / 2 + 1.6, -long / 2 - 1.6, long / 2 + 1.6)
    field(m, height, box, "ridge_soil", .38, seed)
    hull(m, height, box, "ridge_far", 1.05)
    stones(m, height, box, "ridge_clod", round(long * 7), (.06, .26), seed + 1, 1.0)
    weeds(m, height, box, ("leaf_olive", "leaf", "leaf_yellow", "leaf_olive"), round(long * 2.2), seed + 2)
    m.done(28)
