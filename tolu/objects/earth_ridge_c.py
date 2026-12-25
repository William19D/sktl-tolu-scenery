"""Ridge of dug soil behind the south edge of the new apron, one length of the low part in the middle: 9.1 m along y, 4.6 m wide, 0.8 m high. Place and extent from the aerial of August 2026 (V1),
surface from the official video of the works (V3, 0:06). Under 12 m long, so that the bake gives it a texture and not plain colours; `place.py` lets the lengths overlap."""
import importlib.util
import os

_s = importlib.util.spec_from_file_location("sktl_earth", os.path.join(os.path.dirname(os.path.abspath(__file__)), "earth.py"))
earth = importlib.util.module_from_spec(_s)
_s.loader.exec_module(earth)


def build(ap):
    earth.ridge("earth_ridge_c", 9.1, 4.6, 0.8, 13)
