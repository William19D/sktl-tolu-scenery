"""Two metres of the low yellow-green hedge of the north lawn (Street View 2014)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)



def build(ap):
    m = Mesh("hedge_yellow", PROTOTYPE + "hedge_yellow")
    plants.hedge(m, 2.06, .80, .55, ("leaf_core", "leaf_yellow", "leaf_yellow", "leaf_olive"), ("leaf_yellow",), 5, 380, .1)
    m.done(35)
