"""Orange cone with a white band, 0.75 m (video of 2024)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("cone", PROTOTYPE + "cone")
    pc.cone(pc.Frame(m, (0, 0), (-1, 0)), 0, 0)
    m.done(35)
