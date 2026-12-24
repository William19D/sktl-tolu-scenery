"""Long shed with an old brown roof beside the coast road. Plan and roof measured on the satellite; height and facades are assumed."""
import importlib.util
import os

from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_service", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "buildings", "service.py"))
sv = importlib.util.module_from_spec(_s)
_s.loader.exec_module(sv)


def build(ap):
    m = Mesh("shed_brown", PROTOTYPE + "shed_brown")
    W, D = 16.5, 7.5
    f = pc.Frame(m, (W / 2, D / 2), (-1, 0))                                  # front towards +y
    wins, sides = [(4.87, 6.27, 1.0, 2.15), (8.99, 10.39, 1.0, 2.15), (13.12, 14.52, 1.0, 2.15)], [(1.65, 2.85, 1.0, 2.15), (4.65, 5.85, 1.0, 2.15)]
    sv.shell(f, W, D, 2.8, "cream_wall", [(1.61, 2.51, .1, 2.2), *wins], right=sides, back=wins, left=sides, gable=4.6)
    pc.door(f, 1.61, 2.51, 2.2, 1, "wood")
    for g, spans in ((f, wins), (f.at(W, 0, 0, 90), sides), (f.at(W, -D, 0, 180), wins), (f.at(0, -D, 0, -90), sides)):
        for o in spans:
            pc.window(g, o, 2)
    sv.gable_roof(f, W, D, 2.8, 4.6, .6, .5, "shed_roof")
    f.box(-.5, W + .5, -D - .5, 1.2, -1.0, .1, "concrete_old")
    m.done(30)
