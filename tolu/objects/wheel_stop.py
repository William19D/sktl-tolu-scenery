"""Yellow wheel stop of the car park, 1.2 m long (Street View 2014)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("wheel_stop", PROTOTYPE + "wheel_stop")
    m.hexa([(-.6, -.11, -.05), (.6, -.11, -.05), (.6, .11, -.05), (-.6, .11, -.05)], [(-.57, -.06, .13), (.57, -.06, .13), (.57, .06, .13), (-.57, .06, .13)], "kerb_yellow")
    m.done()
