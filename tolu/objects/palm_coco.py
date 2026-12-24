"""Tall coconut palm, 9 m to the crown."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)

import math
import random


def build(ap):
    m, rnd = Mesh("palm_coco", PROTOTYPE + "palm_coco"), random.Random(12)
    h = 7.6
    m.pipe([(0, 0, -.4), (.10, 0, 1.2), (.42, .05, h * .45), (.95, .12, h * .8), (1.35, .15, h)], .13, "trunk", 9)
    m.tube((0, 0, -.4), (.03, 0, .5), .24, "trunk", 9, .15)
    for i in range(20):
        plants.frond(m, (1.35, .15, h), i * 2.39996, math.radians(74 - 6.2 * i), rnd.uniform(3.0, 3.6), .75, math.radians(75), ("leaf_palm", "leaf_olive", "leaf_palm"), rnd, 9)
    for i in range(6):
        a = i * 1.05
        m.tube((1.35 + .22 * math.cos(a), .15 + .22 * math.sin(a), h - .32), (1.35 + .22 * math.cos(a), .15 + .22 * math.sin(a), h - .08), .11, "leaf_olive", 7)
    m.done(40)
