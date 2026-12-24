"""Slender palm of about 5.5 m beside the terminal (video of August 2026)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)

import math
import random


def build(ap):
    m, rnd = Mesh("palm_slim", PROTOTYPE + "palm_slim"), random.Random(11)
    h = 3.7
    m.pipe([(0, 0, -.4), (.02, 0, .3), (.05, .02, h * .5), (.03, .03, h)], .085, "trunk", 9)
    m.tube((0, 0, -.4), (0, 0, .25), .14, "trunk", 9, .09)
    m.tube((.03, .03, h - .05), (.03, .03, h + .85), .075, "crownshaft", 9, .05)
    for i in range(15):
        plants.frond(m, (.03, .03, h + .8), i * 2.39996, math.radians(72 - 6.0 * i), rnd.uniform(1.75, 2.1), .50, math.radians(80), ("leaf_palm", "leaf", "leaf_palm"), rnd)
    m.done(40)
