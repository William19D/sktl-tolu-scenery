"""Heap of base material at the end of the strip that is not poured yet: four truck loads melted into one, 1.9 m high, with the bite of the loader on its -y side.
Shape and colour from the official video of the works (V3, 0:31 to 0:38)."""
import importlib.util
import math
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_earth", os.path.join(os.path.dirname(os.path.abspath(__file__)), "earth.py"))
earth = importlib.util.module_from_spec(_s)
_s.loader.exec_module(earth)


def build(ap):
    m = Mesh("heap_base", PROTOTYPE + "heap_base")
    body, big, small = earth.cones([(-2.0, .1, 1.78), (-.25, .75, 2.05), (1.85, .25, 1.72), (.75, -.85, 1.5)]), earth.noise(5, .95), earth.noise(8, .36)

    def height(x, y):
        z = body(x, y)
        z = min(z, 1.25 * (math.hypot((x - .1) * .8, y + 4.35) - 2.35) + .12 * big(x + 9, y))                  # fresh face where the loader digs
        return z + (.11 * big(x, y) + .07 * small(x, y)) * min(1, max(.25, z / .5))
    box = (-5.4, 5.3, -4.4, 4.9)
    earth.field(m, height, box, "base_heap", .28, 3)
    earth.hull(m, height, box, "heap_far", .9)
    earth.stones(m, height, box, "base_stone", 120, (.04, .13), 4)
    m.done(30)
