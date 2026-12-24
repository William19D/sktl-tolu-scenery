"""Helpers for the plants of SKTL: solid leaves, no transparent textures. Loaded by the hedge, bush and palm models."""
import math
import random


def tuft(m, x, y, z, nx, ny, nz, size, mat, rnd):
    """One pointed leaf with a fold, leaning along (nx, ny, nz)."""
    a = rnd.uniform(0, 2 * math.pi)
    ux, uy, uz = math.cos(a), math.sin(a), rnd.uniform(-.4, .6)
    k = ux * nx + uy * ny + uz * nz
    ux, uy, uz = ux - k * nx, uy - k * ny, uz - k * nz
    q = math.sqrt(ux * ux + uy * uy + uz * uz) or 1
    ux, uy, uz = ux / q, uy / q, uz / q
    vx, vy, vz = ny * uz - nz * uy, nz * ux - nx * uz, nx * uy - ny * ux
    s, w, h = size, size * .42, size * .45
    m.double([(x - ux * s * .1 - nx * .08, y - uy * s * .1 - ny * .08, z - uz * s * .1 - nz * .08),          # the stem starts inside the core
              (x + ux * s * .45 + vx * w + nx * h, y + uy * s * .45 + vy * w + ny * h, z + uz * s * .45 + vz * w + nz * h),
              (x + ux * s + nx * h * 1.1, y + uy * s + ny * h * 1.1, z + uz * s + nz * h * 1.1),
              (x + ux * s * .45 - vx * w + nx * h, y + uy * s * .45 - vy * w + ny * h, z + uz * s * .45 - vz * w + nz * h)], mat)


def hedge(m, length, width, height, mats, flowers, seed, leaves=230, share=.12):
    """Clipped hedge along +y with an uneven face; the core enters the ground."""
    rnd = random.Random(seed)
    ny_, w = max(3, round(length / .45)), width / 2
    ring = [(-w, 0), (-w * 1.04, height * .55), (-w * .72, height * .94), (0, height), (w * .72, height * .94), (w * 1.04, height * .55), (w, 0)]
    rows = []
    for j in range(ny_ + 1):
        e = 0 if j in (0, ny_) else 1
        rows.append([(x + e * rnd.uniform(-.05, .05), length * j / ny_, -.2 if z == 0 else z + e * rnd.uniform(-.05, .05)) for x, z in ring])
    for p, q in zip(rows, rows[1:]):
        for i in range(len(ring) - 1):
            m.face([p[i], q[i], q[i + 1], p[i + 1]], mats[0])
    m.face(rows[0], mats[0])
    m.face(rows[-1][::-1], mats[0])
    for i in range(leaves):
        y, side = rnd.uniform(.02, length - .02), rnd.random()
        if side < .36:
            x, z, n = rnd.uniform(-w * .8, w * .8), height * .95, (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), .9)
        else:
            s = 1 if side < .68 else -1
            z = height * rnd.uniform(.08, .9)
            x, n = s * w * (1.0 if z < height * .6 else .86), (s * .85, rnd.uniform(-.3, .3), .42)
        k = math.sqrt(sum(c * c for c in n))
        if i % 9 == 0:                                                     # the two ends
            e = i % 2
            x, y, z, n, k = rnd.uniform(-w, w) * .9, (length - .03 if e else .03), height * rnd.uniform(.1, .92), (0, .9 if e else -.9, .3), .95
        flower = rnd.random() < share
        tuft(m, x, y, z, *(c / k for c in n), rnd.uniform(.05, .08) if flower else rnd.uniform(.09, .17), rnd.choice(flowers) if flower else rnd.choice(mats[1:]), rnd)


def bush(m, radius, height, mats, flowers, seed, leaves=260, share=0.0, size=.20):
    """Round bush: low dome with leaves all over."""
    rnd = random.Random(seed)
    n, rows = 12, []
    for j, (r, z) in enumerate(((.92, -.15), (1.0, .35), (.82, .70), (.45, .93))):
        rows.append([(radius * r * math.cos(a) * rnd.uniform(.93, 1.05), radius * r * math.sin(a) * rnd.uniform(.93, 1.05), height * z if z > 0 else z)
                     for a in (2 * math.pi * i / n for i in range(n))])
    for p, q in zip(rows, rows[1:]):
        for i in range(n):
            k = (i + 1) % n
            m.face([p[i], p[k], q[k], q[i]], mats[0])
    top = (0, 0, height)
    for i in range(n):
        m.face([rows[-1][i], rows[-1][(i + 1) % n], top], mats[0])
    for i in range(leaves):
        a, e = rnd.uniform(0, 2 * math.pi), math.asin(rnd.uniform(.05, 1))
        nx, ny, nz = math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)
        flower = rnd.random() < share
        tuft(m, radius * .95 * nx, radius * .95 * ny, height * (.12 + .85 * nz), nx, ny, nz, .07 if flower else rnd.uniform(.7, 1.3) * size,
             rnd.choice(flowers) if flower else rnd.choice(mats[1:]), rnd)


def frond(m, base, turn, rise, length, width, droop, mats, rnd, steps=9, pairs=True):
    """Feather leaf: rib in an arc with long leaflets on both sides that hang a little."""
    c, k = math.cos(turn), math.sin(turn)
    pts, z, x, e = [], base[2], 0.0, rise
    for i in range(steps + 1):
        pts.append((base[0] + c * x, base[1] + k * x, z))
        x += length / steps * math.cos(e)
        z += length / steps * math.sin(e)
        e -= droop / steps
    m.pipe(pts, .018, mats[1], 4)
    for i in range(1, steps * 2):
        f = i / (steps * 2)
        j = min(steps - 1, int(f * steps))
        g = f * steps - j
        p = [pts[j][n] + (pts[j + 1][n] - pts[j][n]) * g for n in range(3)]
        w = width * math.sin(math.pi * min(1, .12 + f * .84)) ** .7
        for s in (-1, 1):
            tip = (p[0] - k * s * w + c * w * .55, p[1] + c * s * w + k * w * .55, p[2] - w * rnd.uniform(.25, .55))
            h = length / steps * .30
            mid = [(p[n] + tip[n]) / 2 for n in range(3)]
            mat, a, b = rnd.choice(mats), (mid[0] + c * h * .5, mid[1] + k * h * .5, mid[2] + .04), (mid[0] - c * h * .5, mid[1] - k * h * .5, mid[2] + .04)
            m.double([(p[0] - c * h * .5, p[1] - k * h * .5, p[2]), (p[0] + c * h * .5, p[1] + k * h * .5, p[2]), a, b], mat)
            m.double([b, a, tip], mat)


def helpers():
    return None
