"""Plastic road barrier, 2 m, white or red pairs, between the old and the new apron (video of mid 2026)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("barrier", PROTOTYPE + "barrier")
    pc.jersey_barrier(pc.Frame(m, (0, 0), (0, 1)), 0, 0)
    pc.jersey_barrier(pc.Frame(m, (0, 0), (0, 1)), 2.04, 0, mats=("red", "white"))
    m.done()
