"""Blue stand with a cardboard box on it, beside the doors to the apron (video of February 2024): top at 1.05 m. The front is +y."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("desk_blue", PROTOTYPE + "desk_blue")
    m.box(-.30, .30, -.22, .22, 0, 1.02, "royal")
    m.box(-.33, .33, -.25, .25, 1.02, 1.05, "royal_dark")
    m.box(-.22, .20, -.17, .16, 1.05, 1.34, "cardboard")
    m.box(-.225, .205, -.03, .02, 1.335, 1.345, "cardboard_tape")
    m.done(35)
