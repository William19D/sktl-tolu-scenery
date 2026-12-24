"""Round grey-green bush of the north lawn, 1.1 m high (Street View 2014)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)



def build(ap):
    m = Mesh("bush_silver", PROTOTYPE + "bush_silver")
    plants.bush(m, .95, 1.15, ("leaf_core", "leaf_silver", "leaf_silver", "leaf_grey"), ("leaf_grey",), 7, 430, .05, .16)
    m.done(35)
