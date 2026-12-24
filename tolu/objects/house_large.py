"""Large house with a red tiled roof west of the runway. Plan and roof measured on the satellite; height and facades are assumed."""
import importlib.util
import os

from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_service", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "buildings", "service.py"))
sv = importlib.util.module_from_spec(_s)
_s.loader.exec_module(sv)


def build(ap):
    m = Mesh("house_large", PROTOTYPE + "house_large")
    W, D = 20.0, 13.5
    f = pc.Frame(m, (W / 2, D / 2), (-1, 0))                                  # front towards +y
    wins, sides = [(4.7, 6.1, 1.0, 2.15), (8.7, 10.1, 1.0, 2.15), (12.7, 14.1, 1.0, 2.15), (16.7, 18.1, 1.0, 2.15)], [(3.45, 4.65, 1.0, 2.15), (8.85, 10.05, 1.0, 2.15)]
    sv.shell(f, W, D, 3.0, "plaster_cream", [(1.55, 2.45, .1, 2.2), *wins], right=sides, back=wins, left=sides)
    pc.door(f, 1.55, 2.45, 2.2, 1, "wood")
    for g, spans in ((f, wins), (f.at(W, 0, 0, 90), sides), (f.at(W, -D, 0, 180), wins), (f.at(0, -D, 0, -90), sides)):
        for o in spans:
            pc.window(g, o, 2)
    sv.hip_roof(f, W, D, 3.0, 6.2, .6, "house_red")
    f.box(-.5, W + .5, -D - .5, 1.2, -1.0, .1, "concrete_old")
    m.done(30)
