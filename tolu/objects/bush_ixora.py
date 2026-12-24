"""Red ixora clump at the north-east corner of the sidewalk."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)



def build(ap):
    m = Mesh("bush_ixora", PROTOTYPE + "bush_ixora")
    plants.bush(m, 1.0, .95, ("leaf_core", "leaf_dark", "leaf"), ("flower_red", "flower_orange"), 9, 470, .35, .15)
    m.done(35)
