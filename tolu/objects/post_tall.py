"""One of the four bare concrete posts behind the plant room (video of February 2024): 5.5 m above the ground, .20 m square."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("post_tall", PROTOTYPE + "post_tall")
    m.hexa([(-.11, -.11, -.5), (.11, -.11, -.5), (.11, .11, -.5), (-.11, .11, -.5)], [(-.085, -.085, 5.5), (.085, -.085, 5.5), (.085, .085, 5.5), (-.085, .085, 5.5)], "concrete_old")
    m.done(30)
