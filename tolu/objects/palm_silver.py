"""Silver fan palm (Bismarckia) of the car park garden, 4.5 m."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)

import math
import random


def build(ap):
    m, rnd = Mesh("palm_silver", PROTOTYPE + "palm_silver"), random.Random(13)
    m.tube((0, 0, -.4), (0, 0, 1.7), .24, "trunk", 10, .20)
    for i in range(17):
        turn, rise = i * 2.39996, math.radians(80 - 5.6 * i)
        c, k = math.cos(turn), math.sin(turn)
        L = rnd.uniform(1.2, 1.5)
        q = (c * L * math.cos(rise), k * L * math.cos(rise), 1.6 + L * math.sin(rise))
        m.pipe([(0, 0, 1.55), q], .028, "leaf_silver", 4)
        # fan: a pleated half disc, facing up and outwards
        up = (-c * math.sin(rise), -k * math.sin(rise), math.cos(rise))
        side, ahead, r = (-k, c, 0), (c * math.cos(rise), k * math.cos(rise), math.sin(rise)), rnd.uniform(.95, 1.15)
        n, pts = 14, []
        for j in range(n + 1):
            g = math.radians(-125 + 250 * j / n)
            f = .09 * (1 if j % 2 else -1)
            rr = r * (1.0 if j % 2 else .72)
            pts.append(tuple(q[x] + rr * (math.cos(g) * ahead[x] + math.sin(g) * side[x]) + (f + .12) * up[x] for x in range(3)))
        for a, b in zip(pts, pts[1:]):
            m.double([q, a, b], rnd.choice(("leaf_silver", "leaf_silver", "leaf_grey")))
    m.done(40)
