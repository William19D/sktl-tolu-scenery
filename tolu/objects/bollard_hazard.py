"""Black and yellow bollard beside the tank north of the apron (video of February 2024), .95 m."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("bollard_hazard", PROTOTYPE + "bollard_hazard")
    for i, c in enumerate(("black", "hazard_yellow", "black", "hazard_yellow", "black")):
        m.tube((0, 0, -.3 if i == 0 else .19 * i), (0, 0, .19 * (i + 1)), .055, c, 12)
    m.done(35)
